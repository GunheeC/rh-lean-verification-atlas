"""Measure the shipped macOS kernels on the same saved Main export. Provenance: AI."""
import argparse
import ctypes
import errno
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import re
import signal
import subprocess
import sys
import time
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

from weekly_records import PIN

TOOLCHAIN = "leanprover/lean4:v4.35.0"
MATHLIB = "56a005855ea17e0b0958f73ec801ae140b0a1679"
LIMIT = 28_000_000_000
PERIOD = 0.05
AXIOMS = ["propext", "Classical.choice", "Quot.sound"]
ROOTS = ["riemannHypothesis", "riemannZeta_eq_zero_re", "LFunction_ne_zero_of_half_lt_re",
         "LFunction_eq_zero_re", "LFunction_eq_zero_re_of_isPrimitive"]
NATIVE = (
    ("leanchecker", ["leanchecker", "--silent", "--from-export"]),
    ("nanoda", ["nanoda_bin"]),
    ("lean4lean", ["lean4lean", "--import"]),
    ("con-leche", ["con-leche"]),
    ("con-ron", ["con-ron"]),
)


def checker_commands():
    spec = [("lake-check", ["lake", "check", "--from-export", "Main.ndjson"])]
    for label, argv in NATIVE:
        spec.append((label, [*argv, "nanoda.json" if label == "nanoda" else "Main.ndjson"]))
    spec.append(("lake-check-paranoid", ["lake", "check", "--paranoid", "--from-export", "Main.ndjson"]))
    return spec


def write_json(path, value):
    temporary = path.with_suffix(path.suffix + ".new")
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")
    temporary.replace(path)


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def hostname_independent_hardware():
    libc = ctypes.CDLL("/usr/lib/libSystem.B.dylib", use_errno=True)
    def sysctl(key):
        buf = ctypes.create_string_buffer(256)
        size = ctypes.c_size_t(len(buf))
        if libc.sysctlbyname(key.encode(), buf, ctypes.byref(size), None, 0):
            raise OSError(ctypes.get_errno(), key)
        return buf.raw[:size.value]
    model = sysctl("hw.model").rstrip(b"\0").decode()
    notebook = re.fullmatch(r"Mac" + r"Book(Pro|Air)([\d,]+)", model)
    if notebook:
        model = f"Apple notebook model {notebook[2]} ({notebook[1]})"
    return {"model": model, "architecture": platform.machine(),
            "memory_bytes": int.from_bytes(sysctl("hw.memsize"), "little"), "os": "Darwin " + platform.release()}


def group_rss(library, group):
    # PROC_PGRP_ONLY enumerates just this fresh process group. PROC_PIDTASKINFO's
    # first two uint64_t fields are virtual and resident size (bytes).
    capacity = 32
    while True:
        pids = (ctypes.c_int * capacity)()
        nbytes = library.proc_listpids(2, group, pids, ctypes.sizeof(pids))
        if nbytes < 0:
            raise OSError(ctypes.get_errno(), "proc_listpids")
        if nbytes < ctypes.sizeof(pids):
            break
        capacity *= 2
    rss = 0
    for pid in pids[:nbytes // ctypes.sizeof(ctypes.c_int)]:
        info = (ctypes.c_uint64 * 16)()
        n = library.proc_pidinfo(pid, 4, 0, info, ctypes.sizeof(info))
        if n >= 16:
            rss += info[1]
        elif ctypes.get_errno() not in (errno.ESRCH, errno.ENOENT):
            raise OSError(ctypes.get_errno(), "cannot monitor active process")
    return rss


DEFERRED = "월간 M2(Linux)에서 측정 예정"
PARANOID_DEFERRED = "Individual external checks deferred to monthly M2 on Linux."


def deferred_cause(command):
    name = Path(command[0]).name
    if name in {"lean4lean", "con-leche", "con-ron"}:
        return DEFERRED
    if name == "lake" and "--paranoid" in command:
        return PARANOID_DEFERRED
    return None


def monitor(output, command):
    # An owner may defer later checkers while a previous metered worker is active.
    stop_file = output.parent / "owner_bound.json"
    reason = deferred_cause(command)
    if stop_file.exists() and reason:
        write_json(output, {"status": "not-run", "exit_code": None, "wall_seconds": None, "peak_rss_bytes": None,
                            "group_rss_sample_peak_bytes": None, "cause": reason})
        return 0
    # The worker is the direct parent. On Darwin wait4 reports ru_maxrss in bytes.
    proc = ctypes.CDLL("/usr/lib/libproc.dylib", use_errno=True)
    start_utc = datetime.now(timezone.utc)
    start = time.monotonic()
    child = subprocess.Popen(command, start_new_session=True)
    sample_peak = 0
    stopped = None
    cutoff = None
    live_nanoda = Path(command[0]).name == "nanoda_bin"
    time_limit = os.environ.get("ATLAS_K1_NANODA_TIME_LIMIT") if live_nanoda else None
    monotonic_deadline = start + float(time_limit) if time_limit is not None else None
    try:
        while True:
            pid, status, usage = os.wait4(child.pid, os.WNOHANG)
            if pid:
                child.returncode = os.waitstatus_to_exitcode(status)
                break
            try:
                rss = group_rss(proc, child.pid)
                sample_peak = max(sample_peak, rss)
                if rss > LIMIT:
                    stopped = "exceeded 32 GB machine"
            except OSError as exc:
                stopped = f"RSS watchdog unavailable: {exc}"
            if live_nanoda and cutoff is None and stop_file.exists():
                cutoff = json.loads(stop_file.read_text()).get("deadline_epoch")
            budget_ended = monotonic_deadline is not None and time.monotonic() >= monotonic_deadline
            if not stopped and (budget_ended or cutoff is not None and time.time() >= cutoff):
                stopped = "Owner timing window ended before the checker completed."
            if stopped:
                try:
                    os.killpg(child.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
            time.sleep(PERIOD)
    except KeyboardInterrupt:
        try:
            os.killpg(child.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        _, status, usage = os.wait4(child.pid, 0)
        child.returncode = os.waitstatus_to_exitcode(status)
        stopped = "Owner timing window ended before the checker completed."
    except BaseException:
        try:
            os.killpg(child.pid, signal.SIGKILL)
        except ProcessLookupError:
            pass
        child.wait()
        raise
    rss = int(usage.ru_maxrss)
    if rss > LIMIT and stopped is None:
        stopped = "exceeded 32 GB machine"
    state = "passed" if child.returncode == 0 else "failed"
    if stopped == "exceeded 32 GB machine":
        state = "resource-limit"
    elif stopped and stopped.startswith("Owner timing window"):
        state = "incomplete"
    elif stopped:
        state = "failed"
    row = {"status": state, "exit_code": child.returncode, "wall_seconds": round(time.monotonic() - start, 6),
           "peak_rss_bytes": rss, "group_rss_sample_peak_bytes": sample_peak, "cause": stopped}
    if state == "incomplete":
        row.update(native_started_at=start_utc.isoformat(), rss_observation_started_at=start_utc.isoformat(),
                   rss_observation_ended_at=datetime.now(timezone.utc).isoformat(), sampling_interval_seconds=PERIOD,
                   observed_peak_rss_bytes=sample_peak)
    write_json(output, row)
    return child.returncode if child.returncode >= 0 else 128 - child.returncode


def run_timed(work, label, args, display, env, stdout=None):
    receipt = work / (label + ".process.json")
    receipt.unlink(missing_ok=True)
    # BSD time may exit 1 while formatting its -l report when kern.clockrate is
    # sandboxed. The nested worker retains the real command exit and kernel rusage.
    log = work / (label + ".stderr")
    with log.open("wb") as err, (stdout or work / (label + ".stdout")).open("wb") as out:
        wrapper = subprocess.run(["/usr/bin/time", "-l", sys.executable, str(Path(__file__).resolve()),
                                  "--child", str(receipt), *map(str, args)], cwd=work, env=env,
                                 stdout=out, stderr=err)
    row = json.loads(receipt.read_text())
    raw = log.read_text(errors="replace")
    timing = re.search(r"(?m)^\s*(\d+(?:\.\d+)?) real\s+.* user\s+.* sys", raw)
    row.update(name=label, command=display, time_l_exit=wrapper.returncode,
               time_l_wall_seconds=float(timing[1]) if timing else None,
               time_l_clockrate_denied="kern.clockrate: Operation not permitted" in raw,
               executable_sha256=digest(Path(args[0])))
    if row["status"] == "failed" and not row["cause"]:
        row["cause"] = f"checker process exited {row['exit_code']} (not classified as a proof rejection)"
    print(f"{label}: {row['status']}, exit={row['exit_code']}, wall={row['wall_seconds']}, rss={row['peak_rss_bytes']}",
          flush=True)
    return row


def blocked(label, command, reason):
    return {"name": label, "command": command, "status": "not-run", "cause": reason,
            "exit_code": None, "wall_seconds": None, "peak_rss_bytes": None}


def git(root, *arguments):
    return subprocess.check_output(["git", "-C", str(root), *arguments], text=True).strip()


def experiment(checkout, binaries, work, roots, output, reuse, export_only, through_nanoda=False, nanoda_time_limit=None):
    if platform.system() != "Darwin":
        raise ValueError("Darwin wait4 and libproc are required")
    checkout, binaries, work, output = [p.resolve() for p in (checkout, binaries, work, output)]
    project = checkout / "grh"
    if work.is_relative_to(checkout) or output.is_relative_to(checkout):
        raise ValueError("measurement outputs must be outside the checkout")
    packages = project / ".lake/packages"
    if git(checkout, "rev-parse", "HEAD") != PIN or git(packages / "mathlib", "rev-parse", "HEAD") != MATHLIB:
        raise ValueError("wrong source pin")
    if (project / "lean-toolchain").read_text().strip() != TOOLCHAIN:
        raise ValueError("wrong toolchain pin")
    version = subprocess.check_output([binaries / "lean", "--version"], text=True).strip()
    if not re.search(r"^Lean \(version 4\.35\.0,", version):
        raise ValueError("binary distribution is not Lean 4.35.0")
    if not (project / ".lake/build/lib/lean/Main.olean").is_file():
        raise ValueError("owner build required")
    work.mkdir(parents=True, exist_ok=True)
    dependencies = json.loads((project / "lake-manifest.json").read_text())["packages"]
    search = [project / ".lake/build/lib/lean", *(packages / p["name"] / ".lake/build/lib/lean" for p in dependencies)]
    env = dict(os.environ, LEAN_PATH=os.pathsep.join(str(p) for p in search), LEAN_ABORT_ON_PANIC="1",
               GIT_ALLOW_PROTOCOL="file", GIT_NO_LAZY_FETCH="1", GIT_TERMINAL_PROMPT="0",
               PYTHONDONTWRITEBYTECODE="1", PATH=str(binaries) + ":/usr/bin:/bin")
    env.pop("ATLAS_K1_NANODA_TIME_LIMIT", None)
    if nanoda_time_limit is not None:
        if not math.isfinite(nanoda_time_limit) or nanoda_time_limit <= 0:
            raise ValueError("nanoda time limit must be positive and finite")
        env["ATLAS_K1_NANODA_TIME_LIMIT"] = str(nanoda_time_limit)
    source = work / "Main.ndjson"
    export_args = ["leanexport", "Main"] + (["--", *roots] if roots else [])
    saved = work / "export_record.json"
    if reuse:
        export = json.loads(saved.read_text())
        if export["command"] != export_args or export["status"] != "completed" or digest(source) != export["sha256"]:
            raise ValueError("resume requires an identical complete export")
    else:
        if source.exists() or saved.exists():
            raise FileExistsError("use a fresh work directory or --reuse-export")
        temporary = work / "Main.ndjson.partial"
        export = run_timed(work, "export", [binaries / export_args[0], *export_args[1:]],
                           export_args, env, stdout=temporary)
        export.update(roots=["Main"], scope="five-public-theorem-closure" if roots else "all-exportable-declarations",
                      selected_constants=roots, sha256=None, size_bytes=None)
        if export["status"] == "passed":
            if not temporary.stat().st_size:
                raise ValueError("empty export")
            temporary.replace(source)
            source.chmod(0o444)
            export.update(status="completed", sha256=digest(source), size_bytes=source.stat().st_size)
        else:
            export["partial_size_bytes"] = temporary.stat().st_size
        write_json(saved, export)
    if export_only and export["status"] == "completed":
        print(f"Common export: {export['size_bytes']} bytes, SHA-256 {export['sha256']}", flush=True)
        return
    config = work / "nanoda.json"
    write_json(config, {"use_stdin": False, "export_file_path": "Main.ndjson", "permitted_axioms": AXIOMS,
                        "unpermitted_axiom_hard_error": False, "num_threads": 4, "nat_extension": True,
                        "string_extension": True})
    records = []
    for label, cmd in checker_commands():
        limit_to_nanoda = through_nanoda or (work / "owner_bound.json").exists()
        reason = deferred_cause(cmd) if limit_to_nanoda else None
        if reason:
            row = blocked(label, cmd, reason)
        elif export["status"] != "completed":
            row = blocked(label, cmd, "A complete export was unavailable.")
        elif label == "lake-check-paranoid" and any(r["status"] == "resource-limit" or
             r["status"] == "failed" and r["peak_rss_bytes"] is None for r in records):
            row = blocked(label, cmd, "At least one individual run exceeded the RSS limit or lacks a usable RSS.")
        else:
            row = run_timed(work, label, [binaries / cmd[0], *cmd[1:]], cmd, env)
            if label.startswith("lake-check"):
                stderr = (work / (label + ".stderr")).read_text(errors="replace")
                stdout = (work / (label + ".stdout")).read_text(errors="replace")
            if label.startswith("lake-check") and "needs Linux namespaces" in stderr + stdout:
                row.update(status="unavailable", cause="Lake's secure wrapper requires Linux bwrap namespaces.")
        records.append(row)
        write_json(work / "observed_rows.json", records)
    stamp = datetime.now(timezone.utc)
    receipt = {"schema_version": 1, "provenance": "ai", "date": stamp.astimezone(ZoneInfo("America/Chicago")).date().isoformat(),
               "completed_at": stamp.isoformat().replace("+00:00", "Z"), "target_commit": PIN,
               "mathlib_commit": MATHLIB, "toolchain": TOOLCHAIN, "lean_version": version, "host": hostname_independent_hardware(),
               "rss_limit_bytes": LIMIT, "sampling_interval_seconds": PERIOD, "export": export, "measurements": records,
               "status": "passed" if all(row["status"] == "passed" for row in records) else "partial"}
    output.parent.mkdir(parents=True, exist_ok=True)
    write_json(output, receipt)


def main():
    if len(sys.argv) > 2 and sys.argv[1] == "--child":
        return monitor(Path(sys.argv[2]), sys.argv[3:])
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("checkout", "bin", "work", "output"):
        parser.add_argument("--" + key, type=Path, required=True)
    parser.add_argument("--five-theorems", action="store_true", help="separate, limited supplemental export")
    parser.add_argument("--reuse-export", action="store_true")
    parser.add_argument("--export-only", action="store_true", help="prepare the verified input ahead of the measurement slot")
    parser.add_argument("--through-nanoda", action="store_true",
                        help="defer subsequent checkers and paranoid to the monthly Linux experiment")
    parser.add_argument("--nanoda-time-limit", type=float, metavar="SECONDS",
                        help="stop nanoda after this many monotonic seconds from process launch")
    args = parser.parse_args()
    experiment(args.checkout, args.bin, args.work, ROOTS if args.five_theorems else [], args.output, args.reuse_export, args.export_only,
               args.through_nanoda, args.nanoda_time_limit)
    return 0


if __name__ == "__main__":
    sys.exit(main())
