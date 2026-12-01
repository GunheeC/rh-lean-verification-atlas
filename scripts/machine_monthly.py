"""Monthly clean target-G rebuild, five axiom queries and sandboxed multi-kernel replay on Linux."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import math
import tarfile
import tempfile
import time
import platform

from machine_lock import machine_build_lock
from weekly_records import PIN, ROOT, json_text

VERSION = "4.35.0"
TOOLCHAIN = "leanprover/lean4:v" + VERSION
MAIN_MODULES_SHA = "809db4d13c9cd7cc0965677eb3f2e870f1bb214d2cc537e46e9c7fb0a521c374"
AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
EXPORTS = {"riemannHypothesis", "riemannZeta_eq_zero_re", "LFunction_ne_zero_of_half_lt_re",
           "LFunction_eq_zero_re", "LFunction_eq_zero_re_of_isPrimitive"}


def utc():
    return datetime.now(timezone.utc).isoformat(timespec="microseconds").replace("+00:00", "Z")


def fingerprint(raw):
    return hashlib.sha256(raw).hexdigest()


def hardware():
    if sys.platform != "darwin":
        return {"model": platform.machine(), "architecture": platform.machine(),
                "memory_bytes": os.sysconf("SC_PHYS_PAGES") * os.sysconf("SC_PAGE_SIZE")}

    def sysctl(key):
        result = subprocess.run(["/usr/sbin/sysctl", "-n", key], capture_output=True, text=True)
        return result.stdout.strip() if result.returncode == 0 else ""
    memory = sysctl("hw.memsize")
    return {"model": sysctl("hw.model") or "unavailable", "architecture": platform.machine(),
            "memory_bytes": int(memory) if memory.isdigit() else None}


def ensure(value, why):
    if not value:
        raise ValueError(why)


def git(repo, *args):
    env = dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_NO_REPLACE_OBJECTS="1",
               GIT_ALLOW_PROTOCOL="file", GIT_TERMINAL_PROMPT="0", GIT_OPTIONAL_LOCKS="0")
    return subprocess.check_output(["git", "-C", str(repo), *args], env=env)


def modules(src):
    names = sorted(".".join(p.relative_to(src).with_suffix("").parts) for p in src.rglob("*.lean"))
    ensure(fingerprint("\n".join(names).encode()) == MAIN_MODULES_SHA, "Unexpected pinned module inventory")
    return names


def prepare(checkout, scratch):
    ensure(git(checkout, "rev-parse", "HEAD").decode().strip() == PIN, "Wrong target G commit")
    # Use Git objects rather than copying any modified source or old project build product.
    archive = scratch / "source.tar"
    with archive.open("wb") as out:
        subprocess.run(["git", "--no-replace-objects", "-C", str(checkout), "archive", PIN, "grh"],
                       env=dict(os.environ, GIT_NO_LAZY_FETCH="1", GIT_ALLOW_PROTOCOL="file"),
                       stdout=out, check=True)
    with tarfile.open(archive) as tar:
        tar.extractall(scratch, filter="data")
    archive.unlink()
    project = scratch / "grh"
    ensure((project / "lean-toolchain").read_text().strip() == TOOLCHAIN, "Wrong toolchain pin")
    import tomllib
    config = tomllib.loads((project / "lakefile.toml").read_text())
    libs = {lib["name"]: lib for lib in config["lean_lib"]}
    ensure(config["srcDir"] == "src" and config["defaultTargets"] == ["Lib", "New", "Main"]
           and libs["Lib"]["globs"] == ["Lib.+"] and libs["New"]["globs"] == ["New.+"]
           and libs["Main"]["roots"] == ["Statements", "Main"], "Unexpected default build scope")
    manifest = json.loads((project / "lake-manifest.json").read_bytes())
    cache = checkout / "grh" / manifest["packagesDir"]
    for package in manifest["packages"]:
        dep = cache / package["name"]
        ensure(dep.is_dir() and not dep.is_symlink(), "Missing local package " + package["name"])
        ensure(git(dep, "rev-parse", "HEAD").decode().strip() == package["rev"], "Wrong dependency pin: " + package["name"])
        ensure(not git(dep, "diff", "--name-only", "--no-ext-diff", "HEAD", "--"), "Modified dependency: " + package["name"])
    copied = project / manifest["packagesDir"]
    copied.parent.mkdir()
    # Copy the packages, including their caches. No package build or checkout is shared for writes.
    subprocess.run(["cp", "-a", "--reflink=auto", "--", str(cache), str(copied)], check=True)
    for path in copied.rglob("*"):
        if path.is_symlink():
            ensure(path.resolve().is_relative_to(copied.resolve()), "External link in dependency snapshot")
    ensure(not (project / ".lake/build").exists(), "Project build products in clean workspace")
    return project


def parse_axioms(text):
    found = {}
    pattern = r"^'([^']+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)\s*$"
    for match in re.finditer(pattern, text, re.M):
        name = match[1]
        ensure(name not in found, "Duplicate axiom result")
        found[name] = [s.strip() for s in (match[2] or "").split(",") if s.strip()]
    ensure(set(found) == EXPORTS and all(set(v) <= AXIOMS for v in found.values()),
           "Missing theorem output or an axiom outside the permitted three")
    return found


# Lake v4.35.0 Lake/CLI/Check.lean names each executable explicitly. The last
# checker is Lean's default kernel; --paranoid adds the other five.
CHECKERS = ("leanchecker-paranoid", "lean4lean", "nanoda_bin", "con-leche", "con-ron", "leanchecker")
BUILD = ["lake", "--no-cache", "build"]
QUERY = ["lake", "env", "lean", "scripts/PrintAxioms.lean"]
PARANOID = ["lake", "check", "--paranoid"]


def blank_checker(name):
    return {"checker": name, "status": "not-run", "exit": None, "elapsed_seconds": None, "peak_rss_bytes": None}


def measure_sandbox(real_bwrap, measurement_dir, arguments):
    """Instrument only the checker processes launched by Lake. Keep the sandbox grants."""
    split = arguments.index("--")
    # Lake ordinarily permits dependency resolution to use the network. All
    # dependencies were copied from verified local pins. Keep that step offline.
    options = [arg for arg in arguments[:split] if arg != "--share-net"]
    argv = [real_bwrap, *options, *arguments[split:]]
    name = Path(arguments[split + 1]).name
    if name not in CHECKERS:
        os.execv(real_bwrap, argv)
    import resource
    tick = time.monotonic()
    proc = subprocess.Popen(argv)
    _, status, usage = os.wait4(proc.pid, 0)
    proc.returncode = os.waitstatus_to_exitcode(status)
    code = proc.returncode if proc.returncode >= 0 else 128 - proc.returncode
    # Linux wait4 reports KiB. This is the maximum individual process RSS
    # for this isolated bwrap invocation, including its checker descendants.
    row = {"checker": name, "status": "passed" if code == 0 else "failed", "exit": code,
           "elapsed_seconds": round(time.monotonic() - tick, 6), "peak_rss_bytes": usage.ru_maxrss * 1024}
    with (Path(measurement_dir) / (name + ".json")).open("x") as out:
        json.dump(row, out)
    return code


def setup_meter(work, real_bwrap):
    # Lake invokes the configured sandbox via env -i. Embed the private receiver
    # directory and the resolved bwrap path in this disposable launcher.
    receiver = work / "checker-meters"
    receiver.mkdir()
    launcher = work / "bwrap-with-meter"
    launcher.write_text(
        f"#!{sys.executable}\nimport sys\nsys.path.insert(0, {str(Path(__file__).resolve().parent)!r})\n"
        "from machine_monthly import measure_sandbox\n"
        f"sys.exit(measure_sandbox({real_bwrap!r}, {str(receiver)!r}, sys.argv[1:]))\n"
    )
    launcher.chmod(0o700)
    return launcher, receiver


def read_meters(directory):
    return [json.loads((directory / (name + ".json")).read_bytes()) if (directory / (name + ".json")).is_file()
            else blank_checker(name) for name in CHECKERS]


def checked_rows(rows):
    ensure([r["checker"] for r in rows] == list(CHECKERS), "Incomplete K1 checker inventory")
    for row in rows:
        if row["status"] == "not-run":
            ensure(row == blank_checker(row["checker"]), "Unrun checker has measurements")
            continue
        ensure(type(row["exit"]) is int and row["exit"] >= 0 and row["status"] == ("passed" if row["exit"] == 0 else "failed")
               and type(row["elapsed_seconds"]) in (int, float) and math.isfinite(row["elapsed_seconds"])
               and row["elapsed_seconds"] >= 0 and type(row["peak_rss_bytes"]) is int and row["peak_rss_bytes"] > 0,
               "Missing or inconsistent checker observations")


def validate_monthly(row):
    ensure(row["stage"] == "M2" and row["target_commit"] == PIN and row["toolchain"] == TOOLCHAIN,
           "Wrong M2 edition or toolchain")
    start = datetime.fromisoformat(row["started_at"])
    end = datetime.fromisoformat(row["completed_at"])
    ensure(start.tzinfo and end.tzinfo and start <= end and row["date"] == end.date().isoformat(), "Invalid M2 dates")
    checked_rows(row["checkers"])
    commands = row["commands"]
    expected = [["lean", "--version"], BUILD, QUERY, PARANOID]
    ensure([cmd["command"] for cmd in commands] == expected[:len(commands)], "Wrong M2 command sequence")
    for cmd in commands:
        ensure(type(cmd["exit"]) is int and type(cmd["seconds"]) in (int, float)
               and math.isfinite(cmd["seconds"]) and cmd["seconds"] >= 0 and re.fullmatch("[0-9a-f]{64}", cmd["output_sha256"]),
               "Invalid M2 command receipt")
    rb = row["rebuild"]
    if len(commands) >= 2:
        ensure(rb["status"] == ("passed" if commands[1]["exit"] == 0 else "failed") and
               start.date() <= datetime.fromisoformat(rb["date"]).date() <= end.date(), "Rebuild status mismatch")
    else:
        ensure(rb == {"status": "not-run", "date": None}, "Claimed an unrun rebuild")
    complete = (len(commands) == 4 and all(c["exit"] == 0 for c in commands)
                and all(r["status"] == "passed" for r in row["checkers"]))
    if row["status"] == "passed":
        ensure(complete and not row["failure"] and row["module_inventory_sha256"] == MAIN_MODULES_SHA
               and parse_axioms(row["axiom_output"]) == row["axioms"]
               and fingerprint(row["axiom_output"].encode()) == commands[2]["output_sha256"],
               "Missing whole-project or per-checker evidence")
    else:
        ensure(row["status"] == "failed" and isinstance(row["failure"], str) and row["failure"], "Missing M2 failure")


def monthly_records(root):
    records = []
    for path in sorted((Path(root) / "targets/G/checks/monthly").glob("*.json")):
        row = json.loads(path.read_bytes())
        validate_monthly(row)
        ensure(path.name == datetime.fromisoformat(row["started_at"]).strftime("%Y%m%dT%H%M%S%fZ.json"),
               "Receipt name differs from M2 start")
        records.append(row)
    return sorted(records, key=lambda row: row["completed_at"])


def run(checkout, log_dir, scratch_dir, root=ROOT):
    ensure(sys.platform == "linux" and shutil.which("bwrap"), "Use Linux with bubblewrap for sandboxed Lake v4.35.0 checks")
    log_dir.mkdir(parents=True, exist_ok=True)
    with machine_build_lock(checkout):
        start = utc()
        stamp = datetime.fromisoformat(start).strftime("%Y%m%dT%H%M%S%fZ")
        row = {"stage": "M2", "target_commit": PIN, "toolchain": TOOLCHAIN, "started_at": start,
               "status": "failed", "failure": None, "module_inventory_sha256": None, "commands": [],
               "hardware": hardware(),
               "rebuild": {"status": "not-run", "date": None}, "axioms": {}, "axiom_output": "",
               "checkers": [blank_checker(name) for name in CHECKERS]}
        with (log_dir / ("G_M2_" + stamp + ".log")).open("xb") as log:
            try:
                with tempfile.TemporaryDirectory(dir=scratch_dir, prefix="rh-m2-") as temp:
                    work = Path(temp)
                    project = prepare(checkout, work)
                    names = modules(project / "src")
                    row["module_inventory_sha256"] = fingerprint("\n".join(names).encode())
                    meter, receiver = setup_meter(work, shutil.which("bwrap"))
                    elan = Path(os.environ.get("ELAN_HOME", Path.home() / ".elan"))
                    bins = elan / "toolchains" / TOOLCHAIN.replace("/", "--").replace(":", "---") / "bin"
                    ensure(all((bins / n).is_file() for n in ("lean", "lake", *CHECKERS)), "Pinned toolchain/checker missing")
                    env = {k: v for k, v in os.environ.items() if k not in {"LEAN_PATH", "LEAN_SRC_PATH", "LEAN_SYSROOT", "LEAN", "LAKE"}}
                    env.update(PATH=str(bins) + os.pathsep + env.get("PATH", ""), GIT_TERMINAL_PROMPT="0",
                               GIT_ALLOW_PROTOCOL="file", GIT_NO_LAZY_FETCH="1", LAKE_NO_CACHE="1", LC_ALL="C",
                               COMPARATOR_BWRAP=str(meter))
                    try:
                        for args in (["lean", "--version"], BUILD, QUERY, PARANOID):
                            output = work / "command.log"
                            tick = time.monotonic()
                            with output.open("wb") as stream:
                                code = subprocess.run([str(bins / args[0]), *args[1:]], cwd=project,
                                                      env=env, stdout=stream, stderr=subprocess.STDOUT).returncode
                            with output.open("rb") as stream:
                                output_hash = hashlib.file_digest(stream, "sha256").hexdigest()
                                stream.seek(0)
                                log.write(("$ " + " ".join(args) + "\n").encode())
                                shutil.copyfileobj(stream, log)
                                log.flush()
                            row["commands"].append({"command": args, "exit": code, "seconds": round(time.monotonic() - tick, 6),
                                                    "output_sha256": output_hash})
                            if args == BUILD:
                                row["rebuild"] = {"status": "passed" if code == 0 else "failed", "date": utc()[:10]}
                            ensure(code == 0, "Command failed: " + " ".join(args))
                            if args[0] == "lean":
                                ensure(re.search(rb"\bversion 4\.35\.0\b", output.read_bytes()), "Wrong Lean toolchain")
                            if args == QUERY:
                                row["axiom_output"] = output.read_text()
                                row["axioms"] = parse_axioms(row["axiom_output"])
                    finally:
                        row["checkers"] = read_meters(receiver)
                    ensure(all(r["status"] == "passed" for r in row["checkers"]), "Incomplete K1 measurement")
                    row["status"] = "passed"
            except (ValueError, OSError, subprocess.CalledProcessError, KeyboardInterrupt, tarfile.TarError) as exc:
                row["failure"] = str(exc) if isinstance(exc, ValueError) else type(exc).__name__ + " (see private log)"
                log.write((str(exc) + "\n").encode())
        row["completed_at"] = utc()
        row["date"] = row["completed_at"][:10]
        validate_monthly(row)
        directory = root / "targets/G/checks/monthly"
        directory.mkdir(parents=True, exist_ok=True)
        with tempfile.NamedTemporaryFile(mode="w", dir=directory, delete=False) as out:
            out.write(json_text(row))
            tmp = Path(out.name)
        try:
            os.link(tmp, directory / (stamp + ".json"))
        finally:
            tmp.unlink()
        print(f"M2 {row['status']} · {stamp}.json")
        return row["status"] == "passed"


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--checkout", type=Path, required=True)
    ap.add_argument("--log-dir", type=Path, default=ROOT.parent / "machine")
    ap.add_argument("--scratch-dir", type=Path, default=Path(tempfile.gettempdir()))
    args = ap.parse_args()
    try:
        checkout, log, scratch = (p.resolve() for p in (args.checkout, args.log_dir, args.scratch_dir))
        ensure(not any(p.is_relative_to(base) for p in (log, scratch) for base in (checkout, ROOT)),
               "Place logs and scratch outside the checkout and atlas")
        sys.exit(0 if run(checkout, log, scratch) else 1)
    except (OSError, ValueError) as exc:
        ap.exit(1, f"M2: {exc}\n")
