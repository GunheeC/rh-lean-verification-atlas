#!/usr/bin/env python3
"""Render the 25-node comparison from the historical census and the live skeleton."""
import argparse
from collections import Counter
import io
import os
from pathlib import Path
import subprocess
import tarfile
import json
import re

from blueprint import ROUTE_LABELS, anchor_url, read

ROOT = Path(__file__).resolve().parents[1]
BASE = "3338a00d8c1e61ac9ed189f8c19f400aa4c607a5"
BASELINE = (
    "RH.1.3", "RH.1.3.1", "RH.1.3.1.1", "RH.1.3.2", "RH.1.3.3", "RH.1.4.3", "RH.1.4.5",
    "RH.2.A.3", "RH.2.A.4", "RH.2.A.8", "RH.2.A.10",
    "RH.2.B.4", "RH.2.B.5", "RH.2.B.6", "RH.2.B.7", "RH.2.B.8", "RH.2.B.9",
    "RH.2.C.4", "RH.2.T.2", "RH.2.T.3", "RH.2.T.4", "RH.2.T.5", "RH.2.T.8", "RH.2.T.9", "RH.2.T.10",
)
DEST = Path("skeleton/evidence/compact_routes.md")


def verify_baseline(root):
    archive = subprocess.check_output(["git", "-C", str(root), "archive", "--format=tar", BASE, "skeleton/nodes"],
                                      env=dict(os.environ, GIT_ALLOW_PROTOCOL="file"))
    with tarfile.open(fileobj=io.BytesIO(archive)) as snapshot:
        nodes = [json.load(snapshot.extractfile(member)) for member in snapshot
                 if member.isfile() and member.name.endswith(".json")]
    ids = {n["id"] for n in nodes if n["anchors"]["G-compact"] is None}
    if len(nodes) != 81 or ids != set(BASELINE) or len(BASELINE) != len(ids):
        raise ValueError("Recorded 25-node cohort differs from the 81-node baseline Git tree")
    print(f"Baseline {BASE[:7]}: {len(ids)} null G-compact anchors among {len(nodes)} nodes.")


def link(node, ko=False):
    uid = node['id']
    file = 'index.ko' if ko else 'index'
    return f"[{uid}](../../site/blueprint/{file}.html#{uid})"


def header(row, targets):
    name, path, first, last = (row[k] for k in ('declaration', 'path', 'line_start', 'line_end'))
    return f"[`{name}` · {path}:{first}–{last}]({anchor_url(targets, 'G-compact', row)})"


def clean(value):
    return " ".join(value.split()).replace("|", r"\|")


def recommendation(branch, ko):
    field = "edition_notes_md_ko" if ko else "edition_notes_md"
    text = branch.get(field)
    if not text:
        raise ValueError(f"{branch['id']} lacks a proposed reading in {field}")
    # Keep the author's own recommendation and reason. Source-recap paragraphs
    # remain in the linked blueprint alongside the full argument.
    paragraphs = [p for p in re.split(r"\n\s*\n", text.strip())
                  if not re.match(r"^(?:G-compact|압축판) [0-9a-f]{7,}", p)]
    if not paragraphs:
        raise ValueError(f"{branch['id']} has no reading comparison beyond the source list")
    proposal = " ".join(paragraphs)
    proposal = re.sub(r"^(?:Reading proposal for RH\.[A-Za-z0-9.]+:\s*|RH\.[A-Za-z0-9.]+ 읽기 제안[.:]\s*)", "", proposal)
    return clean(proposal)


def render(root):
    nodes = {p.stem: read(p) for p in (root / "skeleton/nodes").glob("*.json")}
    targets = read(root / "targets/targets.json")["targets"]
    parents = [nodes[i] for i in BASELINE]
    counts = Counter(n.get("compact_route_relation") for n in parents)
    if not set(counts) <= set(ROUTE_LABELS):
        raise ValueError("A baseline node lacks its compact_route_relation classification")
    branch_count = sum(bool(n['alt_proofs']) for n in parents)
    direct_count = sum(bool(n['anchors']['G-compact']) for n in parents)
    out = ["# Alternative arguments in G-compact · 압축판의 다른 논증", "",
           f"**provenance: ai** · At atlas commit `{BASE}`, exactly 25 of 81 skeleton nodes had a null G-compact "
           f"anchor. This fixed cohort now contains {branch_count} nodes with a linked compact argument and {direct_count} "
           "with a declaration entered directly on the G node. A branch can show how to reach a later common conclusion. "
           "Only the direct-anchor column reports a proposed match to the G node's statement. The degrees of correspondence "
           "and suggested reading orders below are AI drafts. A human verdict requires a separate owner record.", "",
           f"**provenance: ai** · 기준 커밋의 같은 25개 중 연결된 압축판 논증이 있는 노드는 {branch_count}개, "
           f"G 노드 자체에 압축판 선언이 새로 대응된 경우는 {direct_count}개다. 우회 가지에서는 원래 G 보조정리 없이 "
           "압축판이 어느 결론에 합류하는지 확인한다. 전략 분류와 읽기 순서는 AI의 제안이다.", "",
           "**provenance: ai** · "
           + " · ".join(f"{en} / {kr} {counts[k]}" for k,(en,kr) in ROUTE_LABELS.items()) +
           ". Same strategy means the principal steps agree and normalizations may differ. A variant changes intermediate "
           "constructions or estimates. A bypass reaches a downstream target while omitting the original G intermediate. "
           "Each language links to the branch's proof, compact signatures and unresolved comparisons.", "",
           "**provenance: ai** · Replay the historical census and compare these tables with the recorded nodes using "
           "`python3 scripts/compact_routes.py --check --verify-baseline` in a local copy with atlas history. "
           "The ordinary `--check` also works from a source snapshot.", ""]
    for ko in (False, True):
        out.extend(["## 한국어 대조표" if ko else "## English comparison", "",
                    "| G 노드 | 전략 | 직접 대응 선언 | 압축판 가지 · 첫 고정 선언 | 읽기 제안 · provenance: ai |" if ko else
                    "| G node | Route | Direct compact anchor | Compact branch and first pinned declaration | Proposed reading · provenance: ai |",
                    "|---|---|---|---|---|"])
        for n in parents:
            direct = n['anchors']['G-compact'] or []
            direct_cell = ", ".join(header(a, targets) for a in direct) if direct else ("없음" if ko else "None")
            branches = [nodes[i] for i in n["alt_proofs"]]
            if any(not b['anchors'].get('G-compact') or b['anchors'].get('G') for b in branches):
                raise ValueError(f"{n['id']} has a branch outside the compact-only comparison")
            route = "; ".join(link(b, ko) + " · " + header(b['anchors']['G-compact'][0], targets) for b in branches)
            proposal = " ".join(recommendation(b, ko) for b in branches)
            if not branches:
                route = "미연결" if ko else "No branch"
                proposal = clean(n.get('anchor_todos', {}).get('G-compact') or recommendation(n, ko))
            name = n["title_ko" if ko else "title"]
            out.append("| " + " | ".join((link(n, ko) + " · " + clean(name), ROUTE_LABELS[n["compact_route_relation"]][1 if ko else 0],
                                          direct_cell, route, proposal)) + " |")
        out.append("")
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--verify-baseline", action="store_true", help="also compare the 25 IDs with the historical Git tree")
    args = parser.parse_args()
    root = args.root.resolve()
    if args.verify_baseline:
        verify_baseline(root)
    path = root / DEST
    content = render(root)
    if not path.is_file() or path.read_text() != content:
        if args.check:
            parser.exit(1, f"Stale {DEST}\n")
        path.write_text(content)
    print(f"{DEST}: both language tables account for the 25 baseline nodes.")


if __name__ == "__main__":
    main()
