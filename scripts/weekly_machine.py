"""Tie each weekly machine receipt to the packet edition and its machine input list."""
from contextlib import contextmanager
from datetime import datetime
import fcntl
import os
from pathlib import Path
import re

from weekly_records import (PIN, current_meta, get_metas, json_text, read_json,
                            require, write_atomic)

AWAITING_SETUP = "awaiting completion of the owner's pinned G build"
PUBLIC_STATES = {"released", "verdicts-received", "recorded"}


def monthly_snapshot(root, as_of, m1_reason=None):
    """Describe completed M2 attempts as of this packet's M0 timestamp."""
    from machine_monthly import monthly_records
    last = None
    if as_of is not None:
        cutoff = datetime.fromisoformat(as_of)
        for attempt in monthly_records(root):
            if datetime.fromisoformat(attempt["completed_at"]) <= cutoff:
                last = attempt
    if last is None:
        reason = "no monthly Linux/bubblewrap run recorded by this date"
        return {"as_of": as_of, "status": "not-run", "date": None, "reason": reason}
    return {"as_of": as_of, "status": last["status"], "date": last["date"],
            "receipt": datetime.fromisoformat(last["started_at"]).strftime("%Y%m%dT%H%M%S%fZ.json")}


def new_machine(meta):
    return {"schema_version": 1, "week": meta["week"], "target_commit": PIN,
            "edition_sha256": meta["edition_sha256"],
            "machine": "not-run (" + AWAITING_SETUP + ")",
            "m0": {"status": "not-run", "checked_at": None, "reason": "source integrity has not run"},
            "m1": {"status": "not-run", "date": None, "reason": AWAITING_SETUP},
            "m2": monthly_snapshot(None, None, AWAITING_SETUP)}


def result(record):
    a, b = record["m0"], record["m1"]
    if "failed" in (a["status"], b["status"]):
        return "failed"
    if a["status"] == b["status"] == "passed":
        return "passed"
    return "not-run (" + b["reason"] + ")"


def check_evidence(folder, meta, record):
    require(set(record) == set(new_machine(meta)) and type(record["schema_version"]) is int
            and record["schema_version"] == 1 and record["week"] == folder.name == meta["week"]
            and record["target_commit"] == meta["target_commit"] == PIN
            and record["edition_sha256"] == meta["edition_sha256"],
            f"{folder.name}: invalid or superseded machine edition")
    for stage, date_field in (("m0", "checked_at"), ("m1", "date")):
        receipt = record[stage]
        require(isinstance(receipt, dict) and receipt.get("status") in {"passed", "failed", "not-run"},
                f"{folder.name}: missing {stage} result")
        if receipt["status"] == "not-run":
            require(set(receipt) == {"status", date_field, "reason"} and receipt[date_field] is None
                    and isinstance(receipt["reason"], str) and receipt["reason"].strip(),
                    f"{folder.name}: invalid {stage} not-run receipt")
        elif receipt["status"] == "failed":
            require(isinstance(receipt.get(date_field), str) and receipt[date_field]
                    and receipt.get("target_commit") == meta["target_commit"]
                    and receipt.get("edition_sha256") == meta["edition_sha256"]
                    and isinstance(receipt.get("error"), str) and receipt["error"].strip(),
                    f"{folder.name}: failed {stage} needs dated diagnostic")
    if record["m0"]["status"] == "passed":
        from machine_m0 import validate_m0_evidence
        validate_m0_evidence(folder, record["m0"])
    if record["m1"]["status"] == "passed":
        require(record["m0"]["status"] == "passed", "M1 pass requires M0 pass on this edition")
        from machine_m1 import validate_m1_evidence
        validate_m1_evidence(folder, record)
    require(record["m2"] == monthly_snapshot(folder.parent.parent, record["m0"]["checked_at"],
                                              record["m1"].get("reason")),
            f"{folder.name}: M2 snapshot differs from the dated monthly receipts")
    require(record["machine"] == result(record), f"{folder.name}: machine gate disagrees with stage evidence")


def machine_record(folder, meta=None):
    folder = Path(folder)
    if meta is None:
        meta = current_meta(folder)
    require((folder / "machine.json").is_file(), f"{folder.name}: missing machine receipt; release requires machine: passed")
    record = read_json(folder / "machine.json")
    check_evidence(folder, meta, record)
    require((folder / "M1_TYPES.md").is_file() and (folder / "M1_TYPES.md").read_text() == type_page(folder, record),
            f"{folder.name}: declaration type page disagrees with the M1 receipt")
    require((folder / "MACHINE.md").is_file() and (folder / "MACHINE.md").read_text() == render_machine(record),
            f"{folder.name}: machine page differs from its receipt")
    if meta["status"] in PUBLIC_STATES:
        require(record["machine"] == "passed", f"{folder.name}: release requires machine: passed")
    return record


def type_page(folder, record):
    m1 = record["m1"]
    if m1["status"] == "passed":
        from machine_m1 import load_scope, render_types
        return render_types(folder.name, load_scope(folder), m1["declarations"])
    if m1.get("reason") == AWAITING_SETUP:
        detail = "Awaiting the owner’s pinned build and weekly M1. Lean has not printed types for this packet edition."
    else:
        detail = "Declaration types are pending a passing M1 run for this packet edition. [Machine evidence](MACHINE.md)"
    return f"# {folder.name} · Lean declaration types\n\n{detail}\n"


def fenced(text):
    """Preserve output, including blank lines, inside a fence that cannot close early."""
    fence = "`" * (1 + max([2, *(len(m[0]) for m in re.finditer(r"`+", text))]))
    return fence + "\n" + text + ("" if text.endswith("\n") else "\n") + fence


def render_machine(record):
    m0, m1 = record["m0"], record["m1"]
    lines = [f"# {record['week']} · Machine stage", "",
             f"Target G `{record['target_commit']}` · Packet edition `{record['edition_sha256']}`.", "",
             f"**Weekly gate** · {record['machine']}.", "", "[Machine evidence](machine.json) · [Packet metadata](meta.json)", "",
             "## M0 · Source integrity", ""]
    if m0["status"] == "passed":
        lines.extend([f"Passed at {m0['checked_at']}. The checkout matched the target commit. "
                      f"All {m0['range_count']} cited range instances and the four top files matched the pin.", "",
                      "| Pinned file | SHA-256 |", "|---|---|"])
        for path, h in sorted(m0["top_files"].items()):
            lines.append(f"| `{path}` | `{h}` |")
        ref = m0["upstream_main"]
        lines += ["", f"Upstream main · {ref['observation']}. Observed commit: " +
                  (f"`{ref['commit']}`." if ref["commit"] else "unavailable.")]
    else:
        lines.append(m0["status"] + " · " + (m0.get("error") or m0["reason"]))
    lines += ["", "To repeat M0 from the atlas, supply the pinned local source repositories.", "",
              fenced(f"python3.11 scripts/machine_m0.py {record['week']} --checkout G_CHECKOUT --mathlib MATHLIB_GIT --original O_ARCHIVE"),
              "", "Add `--record` to record a new observation."]
    lines.extend(["", "## M1 · Declarations and kernel replay", "",
                  "[Declaration and input inventory](machine_inputs.json) · [Lean type output](M1_TYPES.md)", "",
                  ("The command below inspects the locally built solution using the pinned toolchain." if m1["status"] != "not-run"
                   else "After the owner's pinned build finishes, run the offline weekly M1 command."), "",
                  fenced(f"python3.11 scripts/machine_m1.py {record['week']} --checkout G_CHECKOUT"), ""])
    if m1["status"] == "not-run":
        lines.append("Not run · " + m1["reason"] + ".")
    else:
        lines.extend([f"{m1['status']} · {m1['date']}.", ""])
        if m1.get("error"):
            lines.extend([m1["error"], ""])
        for field in ("host", "toolchain"):
            if field in m1:
                value = m1[field]
                lines.extend([field.title(), "", fenced(json_text(value) if isinstance(value, dict) else str(value)), ""])
        if m1["status"] == "passed":
            lines += [f"Declarations: {len(m1['declarations'])}. Modules replayed: {len(m1['modules'])}. "
                      "[Types printed by Lean](M1_TYPES.md).", "",
                      "The replay used the Lean kernel shipped with this toolchain. The dated gate on this page "
                      "and the [current release status](meta.json) accompany the packet’s original cover. "
                      "Personal verdicts and reading times belong to the owner. *provenance: ai*", ""]
        for run in m1.get("commands", []):
            lines.extend(["### Command", "", fenced(str(run["command"])), "",
                          f"Exit {run['exit']} · {run['elapsed_seconds']} s.", ""])
            for stream in ("stdout", "stderr"):
                lines.extend([stream, "", fenced(run[stream]), ""])
    m2 = record["m2"]
    lines.extend(["", "## M2 · Monthly whole-development check", ""])
    if m2["status"] == "not-run":
        lines.append("Not run · " + m2["reason"] + ".")
    else:
        lines.append(f"{m2['status']} · {m2['date']}. [Monthly receipt](../../targets/G/checks/monthly/{m2['receipt']})")
    if m2["as_of"]:
        lines.append(f"Snapshot at the weekly M0 check ({m2['as_of']}).")
    lines.extend(["", "The monthly check uses a clean target build with pinned dependencies on Linux and sandboxed kernel replay. "
                  "[Build history and reported upstream revision](../../targets/G/machine_checks.md) · "
                  "[Current programme counters](../../PROGRESS.md)", "",
                  "[Weekly K1/K2 evidence](kernel.json) · [Kernel Arena proposal](../../targets/G/checks/KERNEL_ARENA.md)", ""])
    return "\n".join(lines)


@contextmanager
def folder_lock(folder):
    # Lock the directory itself so no stale lockfiles or untracked paths remain.
    descriptor = os.open(folder, os.O_RDONLY)
    try:
        fcntl.flock(descriptor, fcntl.LOCK_EX)
        yield
    finally:
        os.close(descriptor)


def write_stage(folder, stage, payload):
    """Persist one real stage outcome; machine.json is the authoritative receipt."""
    require(stage in {"m0", "m1"}, "Unknown machine stage")
    folder = Path(folder)
    with folder_lock(folder):
        meta = current_meta(folder)
        file = folder / "machine.json"
        record = read_json(file) if file.exists() else new_machine(meta)
        if record["edition_sha256"] != meta["edition_sha256"]:
            record = new_machine(meta)
        require(payload.get("edition_sha256") == meta["edition_sha256"], "Stage ran against a superseded packet edition")
        if stage == "m1":
            require(record["m0"]["status"] == "passed", "Run M0 on the current edition before M1")
        if stage == "m0" and payload["status"] != "passed":
            record["m1"] = dict(status="not-run", date=None, reason="source integrity must pass before M1")
        record[stage] = payload
        record["m2"] = monthly_snapshot(folder.parent.parent, record["m0"]["checked_at"], record["m1"].get("reason"))
        record["machine"] = result(record)
        check_evidence(folder, meta, record)
        write_atomic(folder / "M1_TYPES.md", type_page(folder, record).encode())
        write_atomic(folder / "MACHINE.md", render_machine(record).encode())
        write_atomic(file, json_text(record).encode())
    return record


def machine_counters(root):
    root = Path(root)
    names, modules = set(), set()
    for week, meta in get_metas(root).items():
        record = machine_record(root / "weekly" / week, meta)
        if record["machine"] == "passed":
            m1 = record["m1"]
            names.update(d["name"] for d in m1["declarations"]
                         if d["module"].split(".", 1)[0] in {"Lib", "New", "Main", "Statements", "Challenge"})
            modules.update(m["module"] for m in m1["modules"])
    from machine_monthly import monthly_records
    monthly = monthly_records(root)
    attempts = [row["rebuild"] for row in monthly if row["rebuild"]["status"] != "not-run"]
    last = attempts[-1] if attempts else {"status": "not-run", "date": None}
    latest = monthly[-1] if monthly else {"status": "not-run", "date": None}
    return {"declarations": len(names), "modules": len(modules),
            "last_m2_date": latest["date"], "last_m2_result": latest["status"],
            "last_rebuild_date": last["date"], "last_rebuild_result": last["status"]}
