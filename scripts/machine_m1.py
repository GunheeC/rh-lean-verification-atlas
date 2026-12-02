"""Inspect a pinned weekly solution environment and replay its defining modules, offline."""
import argparse
from datetime import date, datetime, timezone
import json
import math
import os
import platform
from pathlib import Path
import re
import subprocess
import sys
import sysconfig
import time

from machine_lock import machine_build_lock
from machine_monthly import AXIOMS, TOOLCHAIN, git, hardware
from machine_m0 import validate_m0_evidence
from weekly_machine import write_stage
from weekly_records import PIN, ROOT, current_meta, digest, read_json, require, week_name

NAME = re.compile(r"[^\W\d][\w']*(?:\.[^\W\d][\w']*)*")
ROUTINE_ROOTS = {"Init", "Std", "Lean", "Batteries"}
KINDS = {"theorem", "definition", "opaque", "axiom", "inductive", "constructor", "recursor", "quotient"}
VERSION_CMD = ["lean", "--version"]
PROBE_CMD = ["lake", "env", "lean", "--stdin"]
VERSION_LINE = re.compile(r"^Lean \(version 4\.35\.0(?:,|\))", re.M)
AXIOM_LINE = re.compile(r"^'([^'\n]+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)\s*$", re.M)


def named_groups(groups, *, inspected=True):
    names = {}
    for group in groups:
        require(set(group) in ({"reason", "names"}, {"reason", "names", "module"})
                and isinstance(group["reason"], str) and group["reason"].strip()
                and isinstance(group["names"], list) and group["names"], "Empty or undocumented M1 input group")
        module = group.get("module")
        require(module is None or NAME.fullmatch(module), "Invalid M1 defining module")
        for name in group["names"]:
            # Names interpolated into Lean must be identifiers. Additional inputs are
            # compared as strings and may include numeric private indices or macro scopes.
            valid = isinstance(name, str) and name and name.isprintable()
            require(valid and (not inspected or NAME.fullmatch(name)) and name not in names,
                    f"Invalid or duplicate M1 declaration: {name}")
            names[name] = module
    return names


def load_scope(folder):
    scope = read_json(folder / "machine_inputs.json")
    require(set(scope) == {"schema_version", "week", "import_module", "declarations",
                           "additional_inputs", "routine_modules", "packet_statements"}
            and scope["schema_version"] == 1 and scope["week"] == folder.name
            and scope["import_module"] == "Main", "Wrong M1 inventory version, week or solution module")
    declared = named_groups(scope["declarations"])
    named_groups(scope["additional_inputs"], inspected=False)
    require(isinstance(scope["routine_modules"], dict)
            and set(scope["routine_modules"]) <= ROUTINE_ROOTS
            and all(isinstance(s, str) and s.strip() for s in scope["routine_modules"].values()),
            "Only documented toolchain/support library modules may be routine")
    printable = scope["packet_statements"]
    require(isinstance(printable, list) and printable and set(printable) <= declared.keys()
            and len(set(printable)) == len(printable), "Packet statements missing from M1 declarations")
    return scope


def driver(template, scope):
    imports, checks = "-- WEEK_IMPORT", "-- WEEK_DECLARATIONS"
    require(template.count(imports) == template.count(checks) == 1, "Invalid M1 driver template")
    commands = [f"#check @{n}\n#print axioms {n}\n#week_decl {n}" for n in named_groups(scope["declarations"])]
    return template.replace(imports, "import " + scope["import_module"]).replace(checks, "\n".join(commands))


def driver_for(folder, scope):
    path = folder.parent.parent / "targets/G/checks/WeekCheck.lean"
    return driver(path.read_text(), scope)


def inspect_output(stdout, scope):
    expected = named_groups(scope["declarations"])
    allowed = expected.keys() | named_groups(scope["additional_inputs"], inspected=False).keys()
    axioms = {}
    for match in AXIOM_LINE.finditer(stdout):
        name = match[1]
        require(name not in axioms, f"Duplicate #print axioms output: {name}")
        axioms[name] = {a.strip() for a in (match[2] or "").split(",") if a.strip()}
    require(axioms.keys() == expected.keys(), "Incomplete #print axioms output")
    rows = {}
    missing = set()
    for line in stdout.splitlines():
        if not line.startswith("WEEK_DECL "):
            continue
        row = json.loads(line.removeprefix("WEEK_DECL "))
        name = row["name"]
        require(name in expected and name not in rows, f"Unexpected or duplicate Lean result: {name}")
        module = row["module"]
        require(NAME.fullmatch(module) and expected[name] in (None, module), f"Wrong defining module for {name}")
        require(isinstance(row["type"], str) and row["type"].strip()
                and isinstance(row["display_type"], str) and row["display_type"].strip(),
                f"Missing printed type for {name}")
        kind = row["kind"]
        require(kind in KINDS and type(row["has_value"]) is bool, f"Unrecognized kernel declaration {name}")
        require(kind not in {"definition", "opaque", "theorem"} or row["has_value"],
                f"Unavailable private proof or definition body: {name}")
        require(kind != "axiom" or name in AXIOMS, f"Unapproved axiom or unavailable theorem body: {name}")
        require(isinstance(row["axioms"], list) and set(row["axioms"]) == axioms[name]
                and axioms[name] <= AXIOMS, f"Unexpected or inconsistent axioms: {name}")
        for field in ("type_constants", "value_constants"):
            refs = row[field]
            require(isinstance(refs, list) and (field != "value_constants" or row["has_value"] or not refs),
                    f"Invalid direct constants for {name}")
            seen = set()
            for ref in refs:
                callee, origin = ref["name"], ref["module"]
                require(isinstance(callee, str) and callee and callee not in seen and NAME.fullmatch(origin),
                        f"Invalid constant origin for {name}")
                seen.add(callee)
                package = origin.split(".")[0]
                if package != "Mathlib" and package not in scope["routine_modules"] and callee not in allowed:
                    missing.add(f"{name} uses {callee} ({origin}, {field})")
        rows[name] = {**row, "type_sha256": digest(row["type"].encode()), "replay_result": "passed"}
    require(rows.keys() == expected.keys(), "Missing declaration type/value evidence")
    require(not missing, "Missing packet input: " + " | ".join(sorted(missing)))
    return [rows[n] for n in expected]


def render_types(week, scope, declarations):
    by_name = {r["name"]: r for r in declarations}
    lines = [f"# {week} · Lean declaration types", "",
             "Lean printed these statements from the pinned solution environment. "
             "The weekly machine record also contains the fully explicit types and their SHA-256 digests.", ""]
    primary = scope["packet_statements"]
    other = [r["name"] for r in declarations if r["name"] not in primary]
    for title, names in (("Packet statements", primary), ("Other inspected declarations", other)):
        if names:
            lines += ["## " + title, ""]
        for name in names:
            ty = by_name[name]["display_type"]
            lines += [f"### `{name}`", "", "```lean", f"{name} : {ty}", "```", ""]
    return "\n".join(lines)


def replay_command(module):
    # The tool accepts a prefix. Verbose output must name the exact module rechecked.
    return ["lake", "env", "leanchecker", "--verbose", module]


def validate_m1_evidence(folder, record):
    m1 = record["m1"]
    scope = load_scope(folder)
    require(m1["status"] == "passed" and m1["toolchain"] == TOOLCHAIN
            and m1["target_commit"] == PIN and m1["edition_sha256"] == record["edition_sha256"]
            and m1["scope_sha256"] == digest((folder / "machine_inputs.json").read_bytes())
            and m1["driver_sha256"] == digest(driver_for(folder, scope).encode()), "M1 pin, edition or scope changed")
    require(date.fromisoformat(m1["date"]).isoformat() == m1["date"], "Invalid M1 date")
    require(isinstance(m1["host"]["model"], str) and m1["host"]["model"] not in ("", "unavailable")
            and type(m1["host"]["memory_bytes"]) is int and m1["host"]["memory_bytes"] > 0, "Missing M1 hardware")
    cmds = m1["commands"]
    require(isinstance(cmds, list) and len(cmds) >= 3, "Incomplete M1 command transcript")
    for cmd in cmds:
        require(cmd["exit"] == 0 and type(cmd["exit"]) is int
                and type(cmd["elapsed_seconds"]) in (int, float)
                and math.isfinite(cmd["elapsed_seconds"]) and cmd["elapsed_seconds"] >= 0
                and all(isinstance(cmd[key], str) for key in ("stdout", "stderr")), "Incomplete M1 command output")
    require(cmds[0]["command"] == VERSION_CMD and VERSION_LINE.search(cmds[0]["stdout"])
            and cmds[1]["command"] == PROBE_CMD, "Missing pinned Lean version or weekly query")
    declarations = inspect_output(cmds[1]["stdout"], scope)
    require(m1["declarations"] == declarations, "M1 declarations differ from Lean's transcript")
    modules = sorted({d["module"] for d in declarations})
    require([c["command"] for c in cmds[2:]] == [replay_command(m) for m in modules],
            "Incomplete weekly module replay")
    for mod, cmd in zip(modules, cmds[2:], strict=True):
        require(("replaying " + mod) in cmd["stdout"].splitlines(), "Replay did not name exact module: " + mod)
    require(m1["modules"] == [{"module": m, "status": "passed"} for m in modules], "Invalid module replay summary")


def machine_host():
    """Collect the model and physical memory without publishing serials or hostnames."""
    if sys.platform == "darwin":
        host = hardware()
        if host["model"] != "unavailable" and host["memory_bytes"]:
            return host
        profiler = subprocess.run(["/usr/sbin/system_profiler", "-json", "SPHardwareDataType"],
                                  capture_output=True, text=True)
        if profiler.returncode == 0:
            row = json.loads(profiler.stdout)["SPHardwareDataType"][0]
            host["model"] = row.get("machine_model") or host["model"]
            memory = re.fullmatch(r"([0-9.]+)\s*([MGT])B", row.get("physical_memory", ""))
            if memory and not host["memory_bytes"]:
                power = {"M": 2, "G": 3, "T": 4}[memory[2]]
                host["memory_bytes"] = int(float(memory[1]) * 1024 ** power)
    else:
        model = ""
        cpuinfo = Path("/proc/cpuinfo")
        if cpuinfo.is_file():
            m = re.search(r"^(?:model name|Hardware)\s*:\s*(.+)$", cpuinfo.read_text(), re.M)
            model = m[1] if m else ""
        host = {"model": model or sysconfig.get_platform(), "architecture": platform.machine(),
                "memory_bytes": os.sysconf("SC_PHYS_PAGES") * os.sysconf("SC_PAGE_SIZE")}
    # Keep the public family and hardware revision while separating them from hostname-like tokens.
    apple = re.fullmatch(r"MacBook(Pro|Air)([0-9]+,[0-9]+)", host["model"])
    if apple:
        host["model"] = f"Apple notebook model {apple[2]} ({apple[1]})"
    require(host["model"] not in ("", "unavailable") and host["memory_bytes"],
            "Hardware model or physical memory could not be measured")
    return host


def preflight(checkout):
    require(git(checkout, "rev-parse", "HEAD").decode().strip() == PIN, "Wrong G checkout")
    require(not git(checkout, "diff", "--no-ext-diff", "--name-only", "HEAD", "--", "grh"), "Modified G sources")
    project = checkout / "grh"
    require((project / "lean-toolchain").read_text().strip() == TOOLCHAIN, "Wrong project toolchain")
    require((project / ".lake/build/lib/lean/Main.olean").is_file(), "Owner's pinned Main build is unavailable")
    manifest = read_json(project / "lake-manifest.json")
    for dep in manifest["packages"]:
        source = project / manifest["packagesDir"] / dep["name"]
        require(source.is_dir() and git(source, "rev-parse", "HEAD").decode().strip() == dep["rev"]
                and not git(source, "diff", "--no-ext-diff", "--name-only", "HEAD", "--"),
                "Missing or modified pinned dependency: " + dep["name"])
    elan = Path(os.environ.get("ELAN_HOME", Path.home() / ".elan"))
    bins = elan / "toolchains" / TOOLCHAIN.replace("/", "--").replace(":", "---") / "bin"
    require(all((bins / f).is_file() for f in ("lean", "lake", "leanchecker")), "Installed pinned toolchain unavailable")
    env = {k: v for k, v in os.environ.items() if k not in {"LEAN_PATH", "LEAN_SRC_PATH", "LEAN_SYSROOT", "LEAN", "LAKE", "LEAN_CC"}}
    env.update(PATH=str(bins) + os.pathsep + env.get("PATH", ""), GIT_ALLOW_PROTOCOL="file", GIT_NO_LAZY_FETCH="1",
               GIT_TERMINAL_PROMPT="0", LAKE_NO_CACHE="1")
    return project, env


def execute(command, project, env, source=None):
    start = time.monotonic()
    p = subprocess.run(command, cwd=project, env=env, input=source, capture_output=True, encoding="utf-8")
    return {"command": command, "exit": p.returncode, "elapsed_seconds": round(time.monotonic() - start, 3),
            "stdout": p.stdout, "stderr": p.stderr}


def run(folder, checkout):
    with machine_build_lock(checkout):
        meta = current_meta(folder)
        existing = read_json(folder / "machine.json")
        validate_m0_evidence(folder, existing["m0"])
        scope = load_scope(folder)
        prog = driver_for(folder, scope)
        payload = {"status": "failed", "date": datetime.now(timezone.utc).date().isoformat(), "target_commit": PIN,
                   "toolchain": TOOLCHAIN, "edition_sha256": meta["edition_sha256"],
                   "scope_sha256": digest((folder / "machine_inputs.json").read_bytes()), "driver_sha256": digest(prog.encode()),
                   "commands": [], "modules": [], "declarations": []}
        try:
            project, env = preflight(checkout)
            payload["host"] = machine_host()
            def command(args, source=None):
                cmd = execute(args, project, env, source)
                payload["commands"].append(cmd)
                require(cmd["exit"] == 0, f"Command exited {cmd['exit']}: {' '.join(args)}")
                return cmd["stdout"]
            require(VERSION_LINE.search(command(VERSION_CMD)), "Pinned Lean version is unavailable")
            rows = inspect_output(command(PROBE_CMD, prog), scope)
            for module in sorted({d["module"] for d in rows}):
                output = command(replay_command(module))
                require("replaying " + module in output.splitlines(), "Replay did not name exact module: " + module)
                payload["modules"].append({"module": module, "status": "passed"})
            payload.update(status="passed", declarations=rows)
            validate_m1_evidence(folder, {**existing, "m1": payload})
        except (ValueError, OSError, KeyError, subprocess.CalledProcessError) as exc:
            payload["status"] = "failed"
            payload["error"] = str(exc) if isinstance(exc, ValueError) else type(exc).__name__ + " during local inspection"
        write_stage(folder, "m1", payload)
        print(f"M1 {payload['status']}. See {folder.name}/MACHINE.md.")
        if "error" in payload:
            print(payload["error"], file=sys.stderr)
        return payload["status"] == "passed"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("week")
    parser.add_argument("--checkout", type=Path, required=True, help="already-built target G Git checkout")
    args = parser.parse_args()
    try:
        return 0 if run(ROOT / "weekly" / week_name(args.week), args.checkout.resolve()) else 1
    except (ValueError, OSError, KeyError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"M1: {error}\n")


if __name__ == "__main__":
    sys.exit(main())
