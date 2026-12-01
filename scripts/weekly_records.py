"""Pinned weekly packet editions, owner forms, and current target-G evidence."""
import hashlib
import json
import math
import os
import re
import tempfile
from collections import defaultdict
from datetime import date
from pathlib import Path

from signoff_records import ATTESTATION, OBJECTIONS, VERDICTS, require, safe_text
from signoff_yaml import pairs

ROOT = Path(__file__).resolve().parents[1]
PIN = "72fead102f663d5c7a407964a13dc0cf9d977207"
OWNER = {"name": "Gunhee Cho", "affiliation": "Texas State University; TranscendQ",
         "level": "faculty", "maintainer": True}
KINDS = {"definition-unfolding", "computation", "inequality", "case-split",
         "appeal-to-input", "literature", "assembly"}
STATES = {"draft", "reviewed", "released", "verdicts-received", "recorded"}
SOURCES = {"G", "O", "Mathlib", "Mathlib-O"}
LANGUAGES = ("PACKET.md", "PACKET.ko.md")
SUPPLEMENTS = ("comparison.md", "comparison.diff", "comparison.py")
SHA = r"[0-9a-f]{64}"
UNIT = r"G-[0-9]{3}"
STEP = UNIT + r"-S[1-9][0-9]*"
RECORD = re.compile(rf"(\d{{4}}-\d{{2}}-\d{{2}})_({UNIT})_gunhee-cho_([1-9][0-9]*)\.yaml")
FIELDS = ("week", "target", "target_commit", "estimated_hours", "status", "units", "steps",
          "packet_sha256", "edition_sha256")
TIMED_HEADER = "| Step ID | Verdict | time_minutes | Notes |"
LEGACY_HEADER = "| Step ID | Verdict | Notes |"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def json_text(obj):
    return json.dumps(obj, ensure_ascii=False, indent=2) + "\n"


def fingerprint(obj):
    return digest(json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode())


def read_json(path):
    return json.loads(path.read_bytes(), object_pairs_hook=pairs)


def write_atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as out:
        temp = Path(out.name)
        try:
            out.write(data)
            out.flush()
            os.fsync(out.fileno())
        except BaseException:
            temp.unlink(missing_ok=True)
            raise
    try:
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


def week_name(name):
    m = re.fullmatch(r"(\d{4})-W(\d{2})", name)
    require(m, "Invalid ISO week")
    date.fromisocalendar(int(m[1]), int(m[2]), 1)
    return name


def iso_date(value):
    require(date.fromisoformat(value).isoformat() == value, "Invalid ISO date")
    return value


def split_steps(data):
    """Hash the exact UTF-8 bytes between whole-line delimiters, including line breaks."""
    result = {}
    current = None
    parts = []
    for line in data.splitlines(keepends=True):
        tag = line.rstrip(b"\r\n").decode()
        if tag.startswith("<!-- step "):
            match = re.fullmatch(rf"<!-- step ({STEP}) -->", tag)
            require(match and current is None and match[1] not in result, "Invalid/duplicate step delimiter")
            current = match[1]
            parts = []
        elif tag == "<!-- /step -->":
            require(current and b"".join(parts).strip(), "Unmatched/blank packet step")
            result[current] = digest(b"".join(parts))
            current = None
        elif current:
            parts.append(line)
    require(current is None and result, "Unclosed or missing packet step")
    return result


def edition_hash(meta):
    return fingerprint({k: meta[k] for k in ("week", "target", "target_commit", "units", "steps", "packet_sha256")})


def validate_meta(meta, week):
    require(set(meta) == set(FIELDS), f"{week}: unknown or missing metadata fields")
    require(meta["week"] == week_name(week) and meta["target"] == "G" and meta["target_commit"] == PIN,
            f"{week}: target/commit/week mismatch")
    require(meta["status"] in STATES and type(meta["estimated_hours"]) in (int, float)
            and math.isfinite(meta["estimated_hours"]) and meta["estimated_hours"] > 0,
            f"{week}: invalid status or hours")
    units, steps = meta["units"], meta["steps"]
    require(isinstance(units, list) and units and all(re.fullmatch(UNIT, u) for u in units)
            and len(units) == len(set(units)), f"{week}: invalid units")
    require(isinstance(steps, list) and steps, f"{week}: missing steps")
    for s in steps:
        require(set(s) == {"id", "sha256", "kind", "ranges"} and re.fullmatch(STEP, s["id"])
                and s["kind"] in KINDS and re.fullmatch(SHA, s["sha256"]),
                f"{week}: invalid step")
        require(isinstance(s["ranges"], list) and s["ranges"], f"{s['id']}: missing ranges")
        for r in s["ranges"]:
            require(set(r) == {"source", "path", "start", "end", "sha256"}
                    and r["source"] in SOURCES and re.fullmatch(SHA, r["sha256"]),
                    f"{s['id']}: invalid source range")
            p = r["path"]
            require(isinstance(p, str) and p and not p.startswith("/") and "\\" not in p
                    and all(part not in ("", ".", "..") for part in p.split("/"))
                    and type(r["start"]) is int and type(r["end"]) is int
                    and 1 <= r["start"] <= r["end"], f"{s['id']}: invalid path/range")
    ids = [s["id"] for s in steps]
    require(len(set(ids)) == len(ids) and {sid.rsplit("-S", 1)[0] for sid in ids} == set(units),
            f"{week}: duplicate ID or unit mismatch")
    require(set(LANGUAGES) <= set(meta["packet_sha256"]) <= set(LANGUAGES + SUPPLEMENTS)
            and all(re.fullmatch(SHA, h) for h in meta["packet_sha256"].values())
            and edition_hash(meta) == meta["edition_sha256"], f"{week}: superseded or inconsistent edition hash")


def stamp(folder, meta):
    out = dict(meta)
    by_lang = {}
    out["packet_sha256"] = {}
    for lang in LANGUAGES:
        data = (folder / lang).read_bytes()
        out["packet_sha256"][lang] = digest(data)
        by_lang[lang] = split_steps(data)
        require(list(by_lang[lang]) == [s["id"] for s in meta["steps"]],
                f"{folder.name}/{lang}: ordered step IDs must match metadata")
    for name in SUPPLEMENTS:
        if (folder / name).is_file():
            out["packet_sha256"][name] = digest((folder / name).read_bytes())
    out["steps"] = [{**s, "sha256": fingerprint([by_lang[lang][s["id"]] for lang in LANGUAGES])}
                    for s in meta["steps"]]
    out["edition_sha256"] = edition_hash(out)
    validate_meta(out, folder.name)
    return out


def blank_form(meta):
    lines = [f"# {meta['week']} · Owner verdicts", "", f"target: G {PIN}",
             f"edition: {meta['edition_sha256']}", "source:", "total time spent:", "AI assistance used:",
             "attestation:", "", TIMED_HEADER, "|---|---|---|---|"]
    lines.extend(f"| {s['id']} |  |  |  |" for s in meta["steps"])
    return "\n".join(lines) + "\n"


def finalize_packet(folder, meta):
    """Draft authoring helper. Never overwrite a completed or partially edited owner form."""
    folder = Path(folder)
    meta = stamp(folder, meta)
    form = folder / "VERDICTS.md"
    if form.exists():
        old = read_json(folder / "meta.json")
        raw = form.read_bytes()
        previous = blank_form(old)
        # Only the exact untouched previous template may be upgraded automatically.
        legacy = previous.replace("attestation:\n", f"attestation: {ATTESTATION}\n").replace(
            TIMED_HEADER, LEGACY_HEADER).replace("|---|---|---|---|", "|---|---|---|").replace(
            " |  |  |  |\n", " |  |  |\n")
        if raw not in (previous.encode(), legacy.encode()):
            require(old["edition_sha256"] == meta["edition_sha256"] and old["status"] == meta["status"],
                    "Owner form has edits; preserve that submission before revising the packet")
            return meta
    write_atomic(folder / "meta.json", json_text(meta).encode())
    write_atomic(form, blank_form(meta).encode())
    return meta


def current_meta(folder):
    meta = read_json(folder / "meta.json")
    validate_meta(meta, folder.name)
    require(stamp(folder, meta) == meta, f"{folder.name}: superseded step or packet text hash")
    return meta


def get_metas(root):
    root = Path(root)
    targets = read_json(root / "targets/targets.json")
    require(targets["current_target"] == "G" and targets["targets"]["G"]["commit"] == PIN,
            "Weekly programme pin and targets/targets.json differ")
    weekly = root / "weekly"
    found = {}
    ids = set()
    for folder in sorted(weekly.iterdir()):
        if folder.is_dir() and folder.name[:1].isdigit():
            meta = current_meta(folder)
            if meta["status"] in {"released", "verdicts-received", "recorded"}:
                from weekly_machine import machine_record
                machine_record(folder, meta)
            step_ids = {s["id"] for s in meta["steps"]}
            require(not ids.intersection(step_ids), f"{folder.name}: reused step IDs in multiple live packets")
            ids.update(step_ids)
            found[folder.name] = meta
    return found


def parse_form(raw, meta, filled, *, allow_legacy=False):
    # Strip only the Markdown table's one optional padding space. Embedded punctuation,
    # Markdown escapes, Unicode, and all substantive text are retained in the receipt.
    text = raw.decode()
    lines = text.splitlines()
    fields = {}
    for key in ("target", "edition", "source", "total time spent", "AI assistance used", "attestation"):
        matches = [line.partition(":")[2].removeprefix(" ") for line in lines if line.startswith(key + ":")]
        require(len(matches) == 1, f"Missing/duplicate form field: {key}")
        fields[key] = matches[0]
    require(fields["target"] == f"G {PIN}" and fields["edition"] == meta["edition_sha256"],
            "Owner form identifies a superseded edition")
    headers = [line for line in lines if line in (TIMED_HEADER, LEGACY_HEADER)]
    timed = headers == [TIMED_HEADER]
    require(timed or (allow_legacy and headers == [LEGACY_HEADER]), "Expected a verdict table with time_minutes")
    divider = "|---|---|---|---|" if timed else "|---|---|---|"
    require(lines.count(divider) == 1, "Malformed verdict table")
    rows = {}
    for line in lines:
        if not line.startswith("|") or line == headers[0] or line == divider:
            continue
        m = re.fullmatch(r"\| *(" + STEP + r") *\| *([a-z-]*) *\|(.*)\|", line)
        require(m and m[1] not in rows, "Malformed or duplicate verdict row")
        require(m[2] in VERDICTS or (not filled and not m[2]), f"{m[1]}: unknown or blank verdict")
        rest = m[3]
        row = {"verdict": m[2]}
        if timed:
            value, sep, rest = rest.partition("|")
            value = value.strip()
            require(sep and (re.fullmatch("[0-9]+", value) or (not filled and not value)),
                    f"{m[1]}: enter time_minutes as whole nonnegative minutes")
            row["time_minutes"] = int(value) if value else None
        row["notes"] = rest.removeprefix(" ").removesuffix(" ")
        rows[m[1]] = row
    require(list(rows) == [s["id"] for s in meta["steps"]], "Supply each packet step once, in order")
    if filled:
        require(fields["total time spent"].strip() and fields["attestation"].strip(), "Missing time or attestation")
        ai = fields["AI assistance used"]
        require(re.fullmatch(r"none(?:\b.*)?|(?:some|substantial)\b[\s,:;—–-]+\S.*", ai),
                "Supply the AI level and describe any assistance")
    return fields, rows


def chat_date(source):
    m = re.fullmatch(r"transcribed from the owner's message of (\d{4}-\d{2}-\d{2})", source)
    require(m, "Missing owner provenance; supply the owner's commit or dated verbatim transcription")
    return iso_date(m[1])


def parse_provenance(source, proof):
    if proof.get("kind") == "chat":
        require(set(proof) == {"kind", "source", "date"} and proof["source"] == source
                and proof["date"] == chat_date(source), "Invalid transcription provenance")
    else:
        require(set(proof) == {"kind", "commit", "date"} and proof["kind"] == "owner-commit"
                and re.fullmatch(r"[0-9a-f]{40}", proof["commit"])
                and source in ("", "owner commit"), "Invalid owner-commit provenance")
        iso_date(proof["date"])


def record_body(meta, unit, raw, proof, *, allow_legacy=False):
    fields, rows = parse_form(raw, meta, True, allow_legacy=allow_legacy)
    parse_provenance(fields["source"], proof)
    steps = [s for s in meta["steps"] if s["id"].rsplit("-S", 1)[0] == unit]
    require(steps, "Unit outside packet")
    return {"target": "G", "target_commit": PIN, "unit": unit, "week": meta["week"],
            "reader": OWNER, "date": proof["date"], "provenance": proof,
            "edition_sha256": meta["edition_sha256"], "form_sha256": digest(raw),
            "step_sha256": {s["id"]: s["sha256"] for s in steps},
            "rows": {s["id"]: rows[s["id"]] for s in steps}, "attestation": fields["attestation"],
            "total_time_spent": fields["total time spent"], "ai_assistance_used": fields["AI assistance used"]}


def evidence(folder, h, ext):
    require(re.fullmatch(SHA, h), "Invalid receipt digest")
    return folder / "evidence" / (h + ext)


def load_records(root, metas):
    records = []
    receipts = set()
    for path in sorted((root / "signoffs/records").glob("*.yaml")):
        m = RECORD.fullmatch(path.name)
        if not m:
            continue
        r = read_json(path)
        try:
            require(r["week"] in metas and r["date"] == m[1] and r["unit"] == m[2],
                    "Filename or week mismatch")
            folder = root / "weekly" / r["week"]
            ed = read_json(evidence(folder, r["edition_sha256"], ".json"))
            validate_meta(ed, r["week"])
            raw = evidence(folder, r["form_sha256"], ".md").read_bytes()
            expected = record_body(ed, r["unit"], raw, r["provenance"], allow_legacy=True)
            require(fingerprint(r) == fingerprint(expected),
                    "Record differs from its edition or the owner's verbatim form")
            if r["provenance"]["kind"] == "owner-commit":
                from weekly_provenance import owner_commit
                proof = owner_commit(root, folder, r["provenance"]["commit"], raw, ed)
                require(proof == r["provenance"], "Git proof date/identity differs from the recorded provenance")
            key = (r["unit"], r["form_sha256"])
            require(key not in receipts, "Duplicate receipt for this unit")
            receipts.add(key)
        except (KeyError, TypeError, ValueError, OSError) as err:
            raise ValueError(f"{path.name}: {err}") from err
        records.append((path.name, r))
    return sorted(records, key=lambda item: (item[1]["date"], int(RECORD.fullmatch(item[0])[3]), item[0]))


def second_readers(root, records):
    """An explicit, independently attributed response can close one named objection."""
    prior = dict(records)
    resolved = {}
    for p in sorted((root / "questions/weekly-resolutions").glob("*.json")):
        r = read_json(p)
        require(set(r) == {"record", "step", "step_sha256", "reader", "date", "attestation",
                           "explanation", "source", "verdict"}, f"{p.name}: incomplete resolution")
        old = prior.get(r["record"])
        sid = r["step"]
        require(old and old["rows"].get(sid, {}).get("verdict") in OBJECTIONS
                and old["step_sha256"][sid] == r["step_sha256"], f"{p.name}: wrong objection/text")
        require(isinstance(r["reader"], str) and r["reader"].strip()
                and " ".join(r["reader"].split()).casefold() != OWNER["name"].casefold()
                and all(isinstance(r[k], str) and r[k].strip() for k in ("attestation", "explanation", "source"))
                and iso_date(r["date"]) >= old["date"] and r["verdict"] == "checked-correct",
                f"{p.name}: explicit, dated second-reader resolution required")
        require(r["source"] == f"transcribed from {r['reader']}'s message of {r['date']}",
                f"{p.name}: identify the second reader's dated verbatim response")
        require((r["record"], sid) not in resolved, f"{p.name}: duplicate resolution for this objection")
        resolved[(r["record"], sid)] = p.name
    return resolved


def summarize(metas, records, resolved):
    steps = {s["id"]: (m, s) for m in metas.values() for s in m["steps"]}
    states = {sid: "awaiting human check" for sid in steps}
    disputes = set()
    for name, r in records:
        for sid, row in r["rows"].items():
            if sid not in steps:
                continue
            meta, step = steps[sid]
            if r["step_sha256"][sid] != step["sha256"]:
                continue
            if row["verdict"] in OBJECTIONS and (name, sid) not in resolved:
                disputes.add((name, sid))
            if r["edition_sha256"] == meta["edition_sha256"]:
                states[sid] = ("resolved by a second reader" if (name, sid) in resolved else row["verdict"])
    for _, sid in disputes:
        states[sid] = "disputed"
    covered = defaultdict(set)
    units = defaultdict(list)
    for sid, state in states.items():
        units[sid.rsplit("-S", 1)[0]].append(state)
        if state == "checked-correct":
            for r in steps[sid][1]["ranges"]:
                if r["source"] == "G" and r["path"].endswith(".lean"):
                    covered[r["path"]].update(range(r["start"], r["end"] + 1))
    counts = {"checked_steps": sum(s == "checked-correct" for s in states.values()), "total_steps": len(states),
              "covered_lines": sum(map(len, covered.values())),
              "checked_units": sum(all(s == "checked-correct" for s in items) for items in units.values()),
              "open_disputes": len(disputes)}
    return counts, states


def complete_submissions(root, records):
    """Only apply an owner form once every unit row in that form has been installed."""
    groups = defaultdict(list)
    for entry in records:
        r = entry[1]
        groups[(r["week"], r["edition_sha256"], r["form_sha256"])].append(entry)
    complete = set()
    for (week, edition, _), group in groups.items():
        archive = read_json(evidence(root / "weekly" / week, edition, ".json"))
        if {r["unit"] for _, r in group} == set(archive["units"]):
            complete.update(n for n, _ in group)
    return [entry for entry in records if entry[0] in complete]


def current_state(root):
    root = Path(root)
    metas = get_metas(root)
    records = complete_submissions(root, load_records(root, metas))
    return summarize(metas, records, second_readers(root, records))


def counters(root=ROOT):
    return current_state(root)[0]


def step_states(root=ROOT):
    return current_state(root)[1]


def question_outputs(root, metas, records, resolved):
    out = {}
    for name, r in records:
        steps = {s["id"]: s for s in metas[r["week"]]["steps"]}
        for sid, row in r["rows"].items():
            if row["verdict"] not in OBJECTIONS:
                continue
            label = "disputed"
            if (name, sid) in resolved:
                label = "resolved by a second reader"
            elif steps.get(sid, {}).get("sha256") != r["step_sha256"][sid]:
                label = "superseded step text"
            path = root / "questions/weekly" / f"{Path(name).stem}_{sid}.md"
            lines = [f"# {sid} · {row['verdict']}", "", f"Status: {label}.", "",
                safe_text(row["notes"]), "", f"[Owner record](../../signoffs/records/{name})", ""]
            if (name, sid) in resolved:
                lines.extend([f"[Second reader’s response](../weekly-resolutions/{resolved[(name, sid)]})", ""])
            out[path] = "\n".join(lines)
    return out


def refresh_questions(root=ROOT):
    root = Path(root)
    metas = get_metas(root)
    records = complete_submissions(root, load_records(root, metas))
    resolved = second_readers(root, records)
    for path, text in question_outputs(root, metas, records, resolved).items():
        write_atomic(path, text.encode())


def validate(root=ROOT):
    root = Path(root)
    try:
        metas = get_metas(root)
        records = load_records(root, metas)
        require(len(complete_submissions(root, records)) == len(records),
                "Interrupted owner intake; rerun the recorder before publication")
        resolved = second_readers(root, records)
        for week, meta in metas.items():
            folder = root / "weekly" / week
            raw = (folder / "VERDICTS.md").read_bytes()
            recorded = meta["status"] == "recorded"
            parse_form(raw, meta, recorded, allow_legacy=recorded)
            if meta["status"] in {"draft", "reviewed"}:
                require(raw == blank_form(meta).encode(), f"{week}: pre-release owner form must be blank")
            if meta["status"] == "recorded":
                require(all((folder / name).is_file() for name in ("REPORT.md", "REPORT.ko.md")),
                        f"{week}: missing week-end report")
                units = {r["unit"] for _, r in records if r["week"] == week
                         and r["edition_sha256"] == meta["edition_sha256"] and r["form_sha256"] == digest(raw)}
                require(units == set(meta["units"]), f"{week}: recorded status lacks matching complete records")
        expected = question_outputs(root, metas, records, resolved)
        require(set((root / "questions/weekly").glob("*.md")) == set(expected), "Incorrect weekly dispute entries")
        for path, text in expected.items():
            require(path.read_text() == text, f"{path.name}: stale dispute entry")
        return []
    except (ValueError, KeyError, TypeError, AttributeError, OSError) as err:
        return [str(err)]


def verify_ranges(metas, sources):
    """Check supplied worktrees using inclusive byte ranges, retaining original line endings."""
    checked = set()
    files = {}
    for m in metas.values():
        for step in m["steps"]:
            for r in step["ranges"]:
                key = (r["source"], r["path"], r["start"], r["end"], r["sha256"])
                if key in checked or r["source"] not in sources:
                    continue
                file = (sources[r["source"]] / r["path"]).resolve()
                require(file.is_relative_to(sources[r["source"]]), "Source file is outside the supplied worktree")
                if file not in files:
                    files[file] = file.read_bytes().splitlines(keepends=True)
                lines = files[file]
                require(r["end"] <= len(lines) and digest(b"".join(lines[r["start"] - 1:r["end"]])) == r["sha256"],
                        f"{step['id']}: source range differs at {key[:4]}")
                checked.add(key)
    return len(checked)


def main():
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", action="append", default=[], metavar="NAME=ROOT",
                        help="optionally rehash raw ranges from G, Mathlib, O or Mathlib-O at its recorded commit")
    parser.add_argument("--refresh-questions", action="store_true",
                        help="regenerate dispute pages after a new step edition or a dated second-reader response")
    args = parser.parse_args()
    try:
        if args.refresh_questions:
            refresh_questions(ROOT)
        sources = {}
        for spec in args.source:
            name, sep, directory = spec.partition("=")
            require(sep and name in SOURCES and directory and name not in sources, "Use one NAME=ROOT per source")
            sources[name] = Path(directory).resolve(strict=True)
        problems = validate(ROOT)
        require(not problems, "\n".join(problems))
        metas = get_metas(ROOT)
        result = counters(ROOT)
        if sources:
            result["source_ranges_rehashed"] = verify_ranges(metas, sources)
        print(json.dumps(result))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.exit(1, f"Weekly packet validation: {exc}\n")


if __name__ == "__main__":
    main()
