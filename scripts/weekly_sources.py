"""Regenerate the weekly source-file register and verify packet ranges against pinned bytes."""
import argparse
import hashlib
import json
import os
import re
import subprocess
from functools import lru_cache
from pathlib import Path, PurePosixPath
from tempfile import NamedTemporaryFile

ATLAS = Path(__file__).resolve().parents[1]
SCOPE = ("Pinned files linked by the target maps and weekly packets. Line counts are physical lines, "
         "including a final unterminated line. SHA-256 covers the complete file bytes.")
LINK = re.compile(r"(https://github\.com/[^/\s]+/[^/\s]+)/blob/([^/\s]+)/([^\s)\]#`>]+)(?:#([^\s)\]`>]+))?")
LINES = re.compile(r"L([1-9]\d*)(?:-L([1-9]\d*))?")


def read_blob(directory, revision, path, archive_blobs):
    if PurePosixPath(path).is_absolute() or '..' in PurePosixPath(path).parts:
        raise ValueError(f"Invalid repository path: {path}")
    if (directory / ".git").exists() or (directory / "objects").is_dir():
        # Read the immutable object, independent of the branch or working-tree contents.
        env = {**os.environ, "GIT_NO_REPLACE_OBJECTS": "1", "GIT_ALLOW_PROTOCOL": "file", "GIT_NO_LAZY_FETCH": "1", "GIT_TERMINAL_PROMPT": "0"}
        return subprocess.check_output(
            ["git", "-C", str(directory), "cat-file", "blob", f"{revision}:{path}"], env=env
        )
    # Some historical distributions have no Git metadata. Accept only files with a pinned blob ID.
    blob_id = archive_blobs.get(path)
    if not blob_id:
        raise ValueError(f"{revision}:{path} needs a local Git repository containing that revision")
    raw = (directory / path).read_bytes()
    if hashlib.sha1(f"blob {len(raw)}\0".encode("ascii") + raw).hexdigest() != blob_id:
        raise ValueError(f"Archive blob differs from pin: {revision}:{path}")
    return raw


def build_register(atlas, args):
    pins = json.loads((atlas / "targets/targets.json").read_bytes())
    sources = {}
    for label, directory in (("G", args.g), ("O", args.o)):
        target = pins["targets"][label]
        sources[label] = (target["repository"], target["commit"], directory, target.get("archive_blobs", {}))
        mathlib_label = "Mathlib" if label == "G" else "Mathlib-O"
        sources[mathlib_label] = (pins["mathlib_repository"], target["mathlib_commit"], args.mathlib, {})
    locations = {(repo, rev): (directory, blobs) for repo, rev, directory, blobs in sources.values()}
    repositories = {repo for repo, _ in locations}
    files = {}

    @lru_cache(maxsize=None)
    def content(repo, rev, path):
        directory, blobs = locations[repo, rev]
        raw = read_blob(directory, rev, path, blobs)
        lines = raw.splitlines(keepends=True)
        url = f"{repo}/blob/{rev}/{path}"
        files[url] = {"lines": len(lines), "sha256": hashlib.sha256(raw).hexdigest()}
        return lines

    for section in ("weekly", "targets"):
        for doc in sorted((atlas / section).rglob("*.md")):
            for repo, rev, path, fragment in LINK.findall(doc.read_text(encoding="utf-8")):
                if repo not in repositories:
                    continue
                if (repo, rev) not in locations:
                    raise ValueError(f"{doc.relative_to(atlas)} links an unpinned revision: {repo} {rev}")
                lines = content(repo, rev, path)
                if fragment:
                    bounds = LINES.fullmatch(fragment)
                    if not bounds or not 1 <= int(bounds[1]) <= int(bounds[2] or bounds[1]) <= len(lines):
                        raise ValueError(f"{doc.relative_to(atlas)}: invalid source range {path}#{fragment}")

    for meta in sorted((atlas / "weekly").glob("*/meta.json")):
        packet = json.loads(meta.read_bytes())
        if packet["target_commit"] != pins["targets"]["G"]["commit"]:
            raise ValueError(f"{meta.relative_to(atlas)}: unexpected target revision")
        for step in packet["steps"]:
            for span in step["ranges"]:
                repo, rev, _, _ = sources[span["source"]]
                path, first, last = span["path"], span["start"], span["end"]
                if f"{repo}/blob/{rev}/{path}" not in files:
                    raise ValueError(f"{step['id']}: no pinned link for {path}")
                lines = content(repo, rev, path)
                if not 1 <= first <= last <= len(lines):
                    raise ValueError(f"{step['id']}: invalid range {path}:{first}-{last}")
                if hashlib.sha256(b"".join(lines[first-1:last])).hexdigest() != span["sha256"]:
                    raise ValueError(f"{step['id']}: range hash differs for {path}:{first}-{last}")
    return {"scope": SCOPE, "files": dict(sorted(files.items()))}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--g", type=Path, required=True, help="G Git checkout or bare repository")
    parser.add_argument("--o", type=Path, required=True, help="O Git checkout, bare repository, or registered archive root")
    parser.add_argument("--mathlib", type=Path, required=True, help="local Mathlib Git repository with both pins")
    parser.add_argument("--check", action="store_true", help="compare with the register without changing it")
    args = parser.parse_args()
    register = build_register(ATLAS, args)
    output = ATLAS / "targets/G/cited_files.json"
    expected = (json.dumps(register, indent=2) + "\n").encode("utf-8")
    if args.check:
        if not output.is_file() or output.read_bytes() != expected:
            raise ValueError("targets/G/cited_files.json differs from the pinned sources")
    else:
        with NamedTemporaryFile(dir=output.parent, delete=False) as temporary:
            temporary.write(expected)
        os.chmod(temporary.name, 0o644)
        os.replace(temporary.name, output)
    print(f"{len(register['files'])} pinned files; source links and packet range hashes verified")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as problem:
        raise SystemExit(str(problem)) from problem
