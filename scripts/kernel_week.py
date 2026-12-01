"""Render the as-of K1 measurements and K2 proposal evidence for each packet."""
import argparse
from datetime import date
from pathlib import Path

from machine_monthly import CHECKERS, blank_checker, monthly_records
from weekly_machine import machine_record
from weekly_records import ROOT, current_meta, digest, json_text, read_json, require, write_atomic

PROPOSAL_DIR = "targets/G/checks/kernel_arena"


def weekly_kernel(folder, day):
    require(date.fromisoformat(day).isoformat() == day, "Invalid kernel evidence date")
    root = folder.parent.parent
    meta = current_meta(folder)
    if (folder / "machine.json").exists() or meta["status"] != "draft":
        machine_record(folder, meta)
    # Monthly K1 and the dated K2 proposal can exist before the packet M0.
    rows = [r for r in monthly_records(root) if r["date"] <= day]
    last = rows[-1] if rows else None
    checkers = last["checkers"] if last else [blank_checker(name) for name in CHECKERS]
    proposals = {}
    for path in sorted((root / PROPOSAL_DIR).glob("*.md")):
        require(date.fromisoformat(path.stem).isoformat() == path.stem, "Proposal filename must be its date")
        proposals[path.stem] = (str(path.relative_to(root)), digest(path.read_bytes()))
    available = [d for d in proposals if d <= day]
    k2 = {"status": "not-run", "evidence": None, "sha256": None, "submitted_at": None}
    if available:
        proposal_path, sha = proposals[available[-1]]
        k2.update(status="evidence-prepared", evidence=proposal_path, sha256=sha)
    existing = folder / "kernel.json"
    if existing.is_file():
        previous = read_json(existing)["k2"]
        if previous.get("evidence") and previous["evidence"].startswith(PROPOSAL_DIR + "/"):
            require((previous["evidence"], previous["sha256"]) in proposals.values(),
                    "A published proposal revision changed; add a new dated revision")
    # A submission is recorded only through an owner's explicit dated receipt.
    submission = root / "targets/G/checks/kernel_arena_submission.json"
    if submission.is_file():
        note = read_json(submission)
        require(note["submitted_by"] == "Gunhee Cho" and date.fromisoformat(note["submitted_at"]).isoformat() == note["submitted_at"]
                and note["target_commit"] == meta["target_commit"] and isinstance(note["public_reference"], str)
                and note["public_reference"].startswith("https://")
                and any(sha == note["proposal_sha256"] and d <= note["submitted_at"]
                        for d, (_, sha) in proposals.items()), "Missing owner submission evidence")
        if note["submitted_at"] <= day:
            k2.update(status="submitted-by-owner", submitted_at=note["submitted_at"],
                      submitted_proposal_sha256=note["proposal_sha256"], public_reference=note["public_reference"])
    return {"week": folder.name, "as_of": day, "target_commit": meta["target_commit"],
            "k1": {"status": last["status"] if last else "not-run", "measured_at": last["completed_at"] if last else None,
                   "checkers": checkers}, "k2": k2}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--week", help="select a packet when explicitly advancing its as-of date")
    ap.add_argument("--as-of", help="YYYY-MM-DD, for the selected packet")
    args = ap.parse_args()
    if bool(args.as_of) != bool(args.week):
        ap.error("--week and --as-of must be used together")
    packets = sorted((ROOT / "weekly").glob("*/meta.json"))
    if args.week:
        packets = [p for p in packets if p.parent.name == args.week]
        require(packets, "Unknown weekly packet")
    for meta in packets:
        folder = meta.parent
        path = folder / "kernel.json"
        if args.as_of:
            day = args.as_of
        elif path.exists():
            day = read_json(path)["as_of"]
        else:
            # Freeze a new snapshot once. Subsequent releases reproduce the stored date.
            day = date.today().isoformat()
        text = json_text(weekly_kernel(folder, day)).encode()
        if args.check:
            require(path.is_file() and path.read_bytes() == text, f"Refresh {folder.name}/kernel.json")
        else:
            write_atomic(path, text)
        print(f"{folder.name}: K1/K2 ledger checked for {day}")


if __name__ == "__main__":
    main()
