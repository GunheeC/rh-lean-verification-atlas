"""Verify the checkout, the four public files and every range in a weekly packet, offline."""
import argparse
from datetime import datetime, timezone
from functools import lru_cache
import json
import os
from pathlib import Path
import re
import subprocess
from urllib.parse import quote

from weekly_records import PIN, ROOT, current_meta, digest, read_json, require, week_name
from weekly_sources import read_blob

TOP_FILES = ("grh/src/Statements.lean", "grh/src/Main.lean", "grh/Challenge.lean", "grh/comparator.json")


def timestamp():
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def git_result(checkout, *args):
    env = {**os.environ, "GIT_OPTIONAL_LOCKS": "0", "GIT_NO_REPLACE_OBJECTS": "1", "GIT_ALLOW_PROTOCOL": "file",
           "GIT_NO_LAZY_FETCH": "1", "GIT_TERMINAL_PROMPT": "0", "GIT_ALLOW_PROTOCOL": "file"}
    return subprocess.run(["git", "-C", str(checkout), *args], capture_output=True, env=env)


def roles(root):
    pins = read_json(root / "targets/targets.json")
    g, o = pins["targets"]["G"], pins["targets"]["O"]
    require(pins["current_target"] == "G" and g["commit"] == PIN, "Unsupported active edition")
    return {"G": (g["repository"], g["commit"]), "O": (o["repository"], o["commit"]),
            "Mathlib": (pins["mathlib_repository"], g["mathlib_commit"]),
            "Mathlib-O": (pins["mathlib_repository"], o["mathlib_commit"])}


def rows(meta):
    return [{"step": step["id"], **span} for step in meta["steps"] for span in step["ranges"]]


def registered(sources, source, path):
    repo, revision = sources[source]
    return f"{repo}/blob/{revision}/{path}"


def source_bytes(checkout, path):
    resolved = (checkout / path).resolve(strict=True)
    require(resolved.is_relative_to(checkout.resolve()), f"Source escapes checkout: {path}")
    return resolved.read_bytes()


def select_mathlib(revision, candidates):
    for candidate in dict.fromkeys(candidates):
        if candidate and candidate.is_dir() and git_result(candidate, "cat-file", "-e", revision + "^{commit}").returncode == 0:
            return candidate
    raise ValueError(f"Local Mathlib object store lacks {revision}; supply --mathlib or --source-cache")


def upstream_observation(checkout, upstream_main=None):
    if upstream_main is not None:
        require(re.fullmatch("[0-9a-f]{40}", upstream_main), "Invalid observed upstream main object ID")
        return {"commit": upstream_main, "observation": "hosted observation", "moved": upstream_main != PIN}
    result = git_result(checkout, "rev-parse", "--verify", "refs/remotes/origin/main^{commit}")
    if result.returncode == 0:
        head = result.stdout.decode().strip()
        return {"commit": head, "observation": "local tracking ref; freshness unknown", "moved": head != PIN}
    return {"commit": None, "observation": "not observed offline", "moved": None}


def check_week(root, week, checkout, *, mathlib=None, original=None, upstream_main=None, source_cache=None):
    """Return an M0 receipt only after checking every item against trusted pin data."""
    root, checkout = Path(root).resolve(), Path(checkout).resolve()
    folder = root / "weekly" / week_name(week)
    meta = current_meta(folder)
    head = git_result(checkout, "rev-parse", "--verify", "HEAD^{commit}")
    require(head.returncode == 0 and head.stdout.decode().strip() == PIN, "Target G checkout HEAD differs from the pin")
    sources = roles(root)
    require(meta["target_commit"] == PIN, "Packet target differs from the pin")
    files = read_json(root / "targets/G/cited_files.json")["files"]
    # The project hosts the historical archive next to rh_notes. A standalone clone may
    # choose its own archive with --original or reuse an authenticated hosted source cache.
    historical = Path(original) if original else root.parent.parent.parent / "alpoge_rh/lean"
    installed = checkout / "grh/.lake/packages/mathlib"
    math_roots = ([Path(mathlib)] if mathlib else []) + [installed, historical / ".lake/packages/mathlib"]
    archive = read_json(root / "targets/targets.json")["targets"]["O"]["archive_blobs"]
    cache = Path(source_cache) if source_cache else None

    @lru_cache(maxsize=None)
    def content(source, path):
        url = registered(sources, source, path)
        require(url in files, f"Missing pinned source-file identity: {source}/{path}")
        revision = sources[source][1]
        if source == "G":
            data = source_bytes(checkout, path)
            require(data == read_blob(checkout, revision, path, {}), f"Target G tracked file differs from pin: {path}")
        elif cache:
            data = source_bytes(cache / source, path)
        elif source == "O":
            data = read_blob(historical, revision, path, archive)
        else:
            repository = select_mathlib(revision, math_roots)
            data = read_blob(repository, revision, path, {})
            # For the live Mathlib dependency, also check what Lean would actually read.
            if source == "Mathlib" and (installed / ".git").exists():
                installed_head = git_result(installed, "rev-parse", "--verify", "HEAD^{commit}")
                require(installed_head.returncode == 0 and installed_head.stdout.decode().strip() == revision,
                      "Installed Mathlib HEAD differs from the pin")
                require(source_bytes(installed, path) == data, f"Installed Mathlib file differs from pin: {path}")
        require(digest(data) == files[url]["sha256"], f"Whole-file SHA-256 differs: {source}/{path}")
        return data

    checked = rows(meta)
    top = {path: digest(content("G", path)) for path in TOP_FILES}
    for row in checked:
        source, path = row["source"], row["path"]
        lines = content(source, path).splitlines(keepends=True)
        first, last = row["start"], row["end"]
        require(1 <= first <= last <= len(lines) and digest(b"".join(lines[first-1:last])) == row["sha256"],
              f"{row['step']}: range differs at {source}/{path}:{first}-{last}")
    return {"status": "passed", "checked_at": timestamp(), "target_commit": PIN,
            "edition_sha256": meta["edition_sha256"], "checkout_head": PIN, "top_files": top,
            "range_count": len(checked), "ranges": checked, "upstream_main": upstream_observation(checkout, upstream_main),
            "error": None}


def validate_m0_evidence(folder, payload):
    folder = Path(folder)
    root = folder.parent.parent
    meta = current_meta(folder)
    sources = roles(root)
    files = read_json(root / "targets/G/cited_files.json")["files"]
    top = {path: files[registered(sources, "G", path)]["sha256"] for path in TOP_FILES}
    expected = rows(meta)
    require(payload["status"] == "passed" and payload["error"] is None and
          payload["target_commit"] == payload["checkout_head"] == meta["target_commit"] == PIN
          and payload["edition_sha256"] == meta["edition_sha256"], "M0 receipt does not describe this weekly edition")
    require(payload["top_files"] == top, "M0 receipt lacks the four exact pinned files")
    require(payload["range_count"] == len(expected) and payload["ranges"] == expected, "M0 receipt lacks exact packet ranges")
    when = payload["checked_at"]
    require(isinstance(when, str) and when.endswith("Z"), "M0 needs a UTC timestamp")
    datetime.fromisoformat(when)
    upstream = payload["upstream_main"]
    observed = upstream["commit"]
    if observed is None:
        require(upstream["observation"] == "not observed offline" and upstream["moved"] is None, "Invalid unknown upstream status")
    else:
        require(isinstance(observed, str) and re.fullmatch("[0-9a-f]{40}", observed)
              and upstream["observation"] in ("hosted observation", "local tracking ref; freshness unknown")
              and upstream["moved"] is (observed != PIN), "Inconsistent upstream main comparison")


def hosted_sources(root, week):
    sources = roles(root)
    meta = current_meta(root / "weekly" / week_name(week))
    files = read_json(root / "targets/G/cited_files.json")["files"]
    requests = sorted({(r["source"], r["path"]) for r in rows(meta) if r["source"] != "G"})
    for source, path in requests:
        repo, rev = sources[source]
        require(repo.startswith("https://github.com/") and re.fullmatch("[0-9a-f]{40}", rev)
              and not any(c in path for c in "\n\r\t") and path[0] != "-", "Invalid hosted source")
        require(registered(sources, source, path) in files, f"Unregistered hosted source: {source}/{path}")
        yield f"{source}/{path}\thttps://raw.githubusercontent.com/{repo.removeprefix('https://github.com/')}/{rev}/{quote(path)}"


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("week")
    p.add_argument("--checkout", type=Path, help="pinned target G Git checkout")
    p.add_argument("--original", type=Path, help="historical O Git or archive root")
    p.add_argument("--mathlib", type=Path, help="local Mathlib Git repository with pinned commits")
    p.add_argument("--source-cache", type=Path, help="files for non-G sources under SOURCE/PATH, authenticated by the pinned register")
    p.add_argument("--upstream-main", help="main commit observed by the hosted workflow")
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--record", action="store_true", help="write this result into the weekly machine record")
    mode.add_argument("--list-hosted-sources", action="store_true", help="print the non-G files needed for this week (TSV)")
    args = p.parse_args()
    try:
        week = week_name(args.week)
        if args.list_hosted_sources:
            for request in hosted_sources(ROOT, week):
                print(request)
            return
        if args.checkout is None:
            p.error("--checkout is required")
        folder = ROOT / "weekly" / week
        edition = current_meta(folder)["edition_sha256"]
        try:
            report = check_week(ROOT, week, args.checkout, mathlib=args.mathlib, original=args.original,
                                source_cache=args.source_cache, upstream_main=args.upstream_main)
        except (OSError, KeyError, ValueError, subprocess.CalledProcessError) as error:
            # Keep paths, hostnames and local usernames out of publishable diagnostics.
            if isinstance(error, OSError):
                detail = f"{type(error).__name__}: source file or Git executable unavailable"
            elif isinstance(error, subprocess.CalledProcessError):
                detail = f"Git could not read the pinned source object (exit {error.returncode})"
            else:
                detail = str(error)
            report = {"status": "failed", "checked_at": timestamp(), "target_commit": PIN,
                      "edition_sha256": edition, "error": detail}
        if args.record:
            from weekly_machine import write_stage
            write_stage(folder, "m0", report)
        print(json.dumps(report, ensure_ascii=False, indent=2))
        if report["status"] != "passed":
            raise SystemExit(1)
    except (OSError, KeyError, ValueError, subprocess.CalledProcessError) as error:
        p.exit(1, f"M0: {error}\n")


if __name__ == "__main__":
    main()
