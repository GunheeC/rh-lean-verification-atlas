#!/usr/bin/env python3
"""Render weekly skeleton reading plans. --check works without a source checkout;
--g reads pinned Git objects to refresh or verify the complete physical source lines.
The displayed Lean text is the exact declaration header, before the definition or proof.
"""
import argparse
from functools import lru_cache
import json
import subprocess
from pathlib import Path
import re
import shutil
import tempfile

from signoff_records import require
from signoff_yaml import pairs
from weekly_records import (KINDS, LANGUAGES, PIN, ROOT, SUPPLEMENTS, UNIT, digest,
                            finalize_packet, json_text, parse_form, read_json, week_name, write_atomic)
from weekly_sources import read_blob


def paragraphs(text):
    """Identify authorship on each informal paragraph while leaving Lean snippets verbatim."""
    return "\n\n".join(block + "\n*provenance: ai*" for block in re.split(r"\n\s*\n", text.strip()))


@lru_cache(maxsize=32)
def pinned_lines(checkout, path):
    return read_blob(checkout, PIN, path, {}).splitlines(keepends=True)


@lru_cache(maxsize=64)
def skeleton_json(root, revision, path):
    require(re.fullmatch(r"[0-9a-f]{40}", revision), "Expected a full atlas skeleton commit")
    try:
        raw = read_blob(root, revision, path, {})
    except (subprocess.CalledProcessError, ValueError) as exc:
        raise ValueError(f"Missing atlas skeleton object {revision}:{path}. Use a local atlas clone "
                         "with the full history containing the reading plan revision.") from exc
    return json.loads(raw, object_pairs_hook=pairs)


def source_rows(step, node, evidence, checkout):
    anchors = {a["declaration"]: a for a in node["anchors"]["G"]}
    selected = step["anchors"]
    require(selected and len(set(selected)) == len(selected) and set(selected) <= anchors.keys(),
            f"{step['id']}: select distinct G declarations anchored on {node['id']}")
    cache = {s["declaration"]: s for s in step.get("sources", [])}
    rows = []
    headers = []
    for name in selected:
        anchor = anchors[name]
        path, first, last, col = (anchor[k] for k in ("path", "line_start", "line_end", "end_column"))
        require(path.startswith("grh/src/") and 1 <= last - first + 1 <= 25,
                f"{name}: expected a G signature of 1–25 lines")
        candidates = [d for d in evidence["files"][path]["declarations"]
                      if (d["declaration"], d["line_start"], d["line_end"], d["end_column"])
                      == (name, first, last, col)]
        require(len(candidates) == 1, f"{name}: missing precise skeleton evidence")
        header = candidates[0]["statement"]
        require(digest(header.encode()) == anchor["statement_sha256"], f"{name}: skeleton header hash differs")
        if checkout:
            lines = pinned_lines(checkout, path)[first - 1:last]
            raw = b"".join(lines)
        else:
            require(name in cache, f"{name}: use --g to initialize exact source lines")
            raw = cache[name]["raw_lines"].encode()
            lines = raw.splitlines(keepends=True)
        require(len(lines) == last - first + 1 and 0 < col <= len(lines[-1].rstrip(b"\r\n")) and
                b"".join(lines[:-1]) + lines[-1][:col] == header.encode(),
                f"{name}: cached source lines do not reproduce the pinned header")
        row = dict(declaration=name, path=path, start=first, end=last,
                   raw_lines=raw.decode(), sha256=digest(raw))
        if not checkout:
            require(cache[name] == row, f"{name}: cached source-range hash or location differs")
        rows.append(row)
        headers.append(header)
    return rows, headers


def render(plan, steps, repository, ko):
    language = "ko" if ko else "en"
    get = lambda entry, key: entry[key + "_" + language]
    intro = ("상태는 초안이다. 판정 전 M1을 통과해야 한다. 편집상 주간 읽기 분량은 3–4시간이다. "
             "아래 Lean 발췌는 고정된 G 원문의 선언부이며 M1의 타입 출력은 [기계 기록](M1_TYPES.md)에 둔다."
             if ko else "Draft pending M1 before owner judging. The editorial reading budget is 3–4 hours. "
             "The Lean excerpts reproduce declaration headers from pinned G; M1 type output belongs in the "
             "[machine record](M1_TYPES.md).")
    intro = plan.get("intro_" + language, intro)
    route = "대상 G 지도" if ko else "Target G map"
    out = ["# " + plan["week"] + " · " + get(plan, "title"), paragraphs(intro),
           paragraphs(get(plan, "scope") + f" [{route}](../../targets/G/MAP.md)"),
           paragraphs(("고정 원문 G" if ko else "Pinned G source") + f" `{PIN}` · " +
                      ("아틀라스 노드 판" if ko else "Atlas skeleton revision") + f" `{plan['skeleton_commit']}`."),
           "## " + ("이번 주의 전제와 배경" if ko else "Inputs and background"),
           paragraphs(get(plan, "inputs"))]
    for step, node, headers in steps:
        title = node["title_ko" if ko else "title"]
        out += [f"<!-- step {step['id']} -->", f"## {step['id']} · {title}"]
        label = "노드" if ko else "Node"
        note = f"{label} [{node['id']}](../../skeleton/nodes/{node['id']}.json) · {step['kind']} · {node['status']}"
        out.append(paragraphs(note))
        focus = step.get("focus_" + language)
        if focus:
            out.append(paragraphs(focus))
        statement, proof = ("statement_md_ko", "proof_md_ko") if ko else ("statement_md", "proof_md")
        text = step.get("statement_" + language) or node.get(statement)
        require(text, f"{step['id']}: missing {language} statement")
        out.append(paragraphs(("**진술.** " if ko else "**Statement.** ") + text))
        if node["status"] == "statement-only":
            sketch = get(step, "boundary")
            label = "**입력으로 쓰는 범위.** " if ko else "**Use as an input.** "
        else:
            sketch = step.get("proof_" + language) or node.get(proof)
            label = "**증명 개요.** " if ko else "**Proof sketch.** "
        require(sketch, f"{step['id']}: missing {language} proof sketch or boundary")
        out.append(paragraphs(label + sketch))
        for row, header in zip(step["sources"], headers, strict=True):
            first, last = row["start"], row["end"]
            fragment = f"L{first}" + (f"-L{last}" if last != first else "")
            location = row["path"] + ":" + str(first) + (f"–{last}" if last != first else "")
            url = f"{repository}/blob/{PIN}/{row['path']}#{fragment}"
            out.append(paragraphs(f"`{row['declaration']}` · [{location}]({url})"))
            out.append("```lean\n" + header + "\n```")
        out += [paragraphs(("**확인 질문.** " if ko else "**Question.** ") + get(step, "question")),
                ("| 판정 · 소유자 | time_minutes · 소유자 |" if ko else "| Verdict · owner | time_minutes · owner |") +
                "\n|---|---|\n|  |  |", "<!-- /step -->"]
    boundary = ("각 긍정 판정은 해당 단계의 진술·논증과 지정된 G 선언 사이의 대응에 한정된다. 입력 정리의 증명과 "
                "다른 노드의 판정은 별도로 기록한다. 소유자는 M1 통과 후 [판정 양식](VERDICTS.md)에 판정과 실제 읽은 시간을 적는다."
                if ko else "A positive verdict concerns the stated step and its correspondence to the cited G declaration. "
                "Input proofs and other nodes have separate records. After M1 passes, the owner enters each verdict "
                "and actual reading time in the [verdict form](VERDICTS.md).")
    out += ["## " + ("판정의 범위" if ko else "Scope of a verdict"), paragraphs(boundary)]
    return "\n\n".join(out) + "\n"


def build(folder, root, repository, checkout=None, check=False):
    plan = read_json(folder / "reading_plan.json")
    week = week_name(folder.name)
    unit = plan["unit"]
    require(plan["week"] == week and plan["target_commit"] == PIN and re.fullmatch(UNIT, unit), "Plan target/week/unit mismatch")
    revision = plan["skeleton_commit"]
    evidence = skeleton_json(root, revision, "skeleton/evidence/statements.json")
    require(evidence["pins"]["G"] == PIN, "Plan edition and skeleton G pin differ")
    steps, metadata = [], []
    for index, step in enumerate(plan["steps"], 1):
        require(step["id"] == f"{unit}-S{index}" and step["kind"] in KINDS and
                re.fullmatch(r"RH(?:\.[A-Za-z0-9]+)+", step["node"]), "Invalid reading step")
        node = skeleton_json(root, revision, "skeleton/nodes/" + step["node"] + ".json")
        rows, headers = source_rows(step, node, evidence, checkout)
        step["sources"] = rows
        steps.append((step, node, headers))
        spans = [dict(source="G", **{k: row[k] for k in ("path", "start", "end", "sha256")}) for row in rows]
        metadata.append(dict(id=step["id"], kind=step["kind"], ranges=spans))
    require(steps, "Empty weekly reading plan")
    meta = dict(week=week, target="G", target_commit=PIN, units=[unit], steps=metadata,
                estimated_hours=3.5, status="draft")
    # Validate the entire new edition and protect partially filled owner records before changing a packet.
    with tempfile.TemporaryDirectory() as directory:
        stage = Path(directory) / week
        stage.mkdir()
        for name in ("meta.json", "VERDICTS.md", *SUPPLEMENTS):
            if (folder / name).is_file():
                shutil.copyfile(folder / name, stage / name)
        old = read_json(stage / "meta.json") if (stage / "meta.json").exists() else None
        if old:
            meta["status"] = old["status"]
            require((stage / "VERDICTS.md").is_file(), f"{week}: existing edition is missing its owner form")
        (stage / "reading_plan.json").write_text(json_text(plan), encoding="utf-8")
        for language in LANGUAGES:
            (stage / language).write_text(render(plan, steps, repository, language == "PACKET.ko.md"), encoding="utf-8")
        edition = finalize_packet(stage, meta)
        if old and old["edition_sha256"] != edition["edition_sha256"]:
            require(old["status"] == "draft", f"{week}: this edition is no longer a draft")
        parse_form((stage / "VERDICTS.md").read_bytes(), edition, False)
        for name in ("reading_plan.json", *LANGUAGES, "meta.json", "VERDICTS.md"):
            path = folder / name
            expected = (stage / name).read_bytes()
            if not path.is_file() or path.read_bytes() != expected:
                require(not check, f"{week}/{name}: rebuild this packet from the source plan")
                write_atomic(path, expected)
    print(f"{week}: {len(steps)} skeleton steps · {edition['edition_sha256']}")


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("weeks", nargs="*", help="ISO weeks (default: all public skeleton reading plans)")
    cli.add_argument("--g", type=Path, help="local pinned G checkout or bare repository for physical source lines")
    cli.add_argument("--check", action="store_true", help="verify generated files in place without changing them")
    args = cli.parse_args()
    try:
        weekly = ROOT / "weekly"
        folders = [weekly / week_name(w) for w in args.weeks] if args.weeks else sorted(p.parent for p in weekly.glob("*/reading_plan.json"))
        require(folders, "No weekly skeleton reading plans found")
        target = read_json(ROOT / "targets/targets.json")["targets"]["G"]
        require(target["commit"] == PIN, "G source pin mismatch")
        for folder in folders:
            build(folder, ROOT, target["repository"], args.g, args.check)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        cli.exit(1, f"{exc}\n")


if __name__ == "__main__":
    main()
