"""Record a complete owner form against the precise weekly edition, then generate reports."""
import argparse
import subprocess
from pathlib import Path

from add_signoff import records_lock
from weekly_records import (ROOT, RECORD, chat_date, current_meta, digest, evidence, get_metas,
                            iso_date, json_text, load_records, parse_form, question_outputs,
                            record_body, require, second_readers, week_name, write_atomic)
from weekly_provenance import owner_commit
from weekly_report import write_reports


def preserve(path, data):
    if path.exists():
        require(path.read_bytes() == data, "Conflicting immutable evidence file")
    else:
        write_atomic(path, data)


def record(root, week, commit=None):
    root = Path(root).resolve()
    folder = root / "weekly" / week_name(week)
    directory = root / "signoffs/records"
    with records_lock(directory):
        meta = current_meta(folder)
        raw = (folder / "VERDICTS.md").read_bytes()
        fields, _ = parse_form(raw, meta, True)
        proof = (owner_commit(root, folder, commit, raw, meta) if commit else
                 {"kind": "chat", "date": chat_date(fields["source"]), "source": fields["source"]})
        require(meta["status"] in {"released", "verdicts-received", "recorded"},
                "Recording requires a released packet")
        metas = get_metas(root)
        existing = load_records(root, metas)
        plans = []
        for unit in meta["units"]:
            body = record_body(meta, unit, raw, proof)
            prefix = f"{body['date']}_{unit}_gunhee-cho_"
            previous = [(n, r) for n, r in existing if r["unit"] == unit and r["form_sha256"] == digest(raw)]
            if previous:
                require(len(previous) == 1 and previous[0][1] == body, "Conflicting provenance for owner form")
                plans.append((previous[0][0], body))
            else:
                serial = max((int(RECORD.fullmatch(n)[3]) for n, _ in existing if n.startswith(prefix)), default=0) + 1
                plans.append((prefix + str(serial) + ".yaml", body))
        # Normalize mutable workflow status before archiving this content edition, so retries
        # from 'recorded' cannot conflict with the original 'released' snapshot.
        archive = dict(meta, status="released")
        preserve(evidence(folder, meta["edition_sha256"], ".json"), json_text(archive).encode())
        preserve(evidence(folder, digest(raw), ".md"), raw)
        for name, body in plans:
            preserve(directory / name, json_text(body).encode())
        records = load_records(root, metas)
        resolutions = second_readers(root, records)
        for path, text in question_outputs(root, metas, records, resolutions).items():
            write_atomic(path, text.encode())
        write_reports(root, week, metas, records, resolutions)
        write_atomic(folder / "meta.json", json_text(dict(meta, status="recorded")).encode())
        return [name for name, _ in plans]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("week", help="ISO packet week, e.g. 2026-W49")
    parser.add_argument("--owner-commit", help="full local owner-authored form-edit commit for the GitHub route")
    args = parser.parse_args()
    try:
        for name in record(ROOT, args.week, args.owner_commit):
            print(name)
    except (ValueError, OSError, KeyError, TypeError, subprocess.CalledProcessError) as err:
        parser.exit(1, f"Weekly intake: {err}\n")


if __name__ == "__main__":
    main()
