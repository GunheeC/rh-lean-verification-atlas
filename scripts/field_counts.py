#!/usr/bin/env python3
"""Render the specialist map and its two feasibility summaries from skeleton node tags."""
import argparse
from collections import Counter
import json
from pathlib import Path
import sys

from paper_from_skeleton import ordered_nodes

ROOT = Path(__file__).resolve().parents[1]
BRANCHES = ("A", "B", "C", "T")
KOREAN = {
    "analytic NT": "해석적 수론",
    "automorphic forms/theta lifts": "보형 형식·세타 올림",
    "Galois representations": "갈루아 표현",
    "p-adic Hodge": "p진 호지 이론",
    "Shimura varieties": "시무라 다양체",
    "harmonic analysis/representation theory": "조화해석·표현론",
    "lattices/geometry of numbers": "격자·수의 기하",
    "algebra/linear algebra": "대수·선형대수",
}
BEGIN = "<!-- BEGIN specialist counts -->"
END = "<!-- END specialist counts -->"


def read_map(root):
    paths = root / "skeleton/nodes"
    members = []
    for branch in BRANCHES:
        parent = f"RH.2.{branch}"
        root_node = json.loads((paths / f"{parent}.json").read_text())
        for i in range(1, 12):
            identifier = f"{parent}.{i}"
            if identifier not in root_node["children"]:
                raise ValueError(f"Historical second-layer node {identifier} is missing from {parent}")
            node = json.loads((paths / f"{identifier}.json").read_text())
            fields = node.get("fields", [])
            if node.get("parent") != parent or not fields or len(fields) != len(set(fields)):
                raise ValueError(f"Check parent and field assignments for {identifier}")
            if set(fields) - KOREAN.keys():
                raise ValueError(f"Unknown specialist field for {identifier}")
            members.append((branch, identifier, fields))
    return members


def field_map(members, scope):
    content = [
        "# Specialist fields for the second-layer map and Reduction",
        "",
        "## Round 14 second-layer baseline",
        "",
        f"**Field assignments · provenance: ai · OpenAI Codex.** The {len(members)} direct subnodes below "
        "identify the expertise needed to read particular statements. A node can call for several fields. "
        "A, B, C and T denote short integral forms, spanning by translates, the lower bound for long "
        "forms and the twisted-lattice determinant argument, respectively. Each node links to its Lean declarations.",
        "",
        "| Specialist field | A | B | C | T | Distinct nodes | Provenance |",
        "|---|---:|---:|---:|---:|---:|---|",
    ]
    for field in KOREAN:
        counts = Counter(branch for branch, _, fields in members if field in fields)
        cells = [field, *(str(counts[b]) for b in BRANCHES), str(sum(counts.values())), "provenance: ai"]
        content.append("| " + " | ".join(cells) + " |")
    content.extend(["", "## Nodes by field", "",
                    "| Field | Nodes requesting this expertise | Provenance |", "|---|---|---|"])
    for field in KOREAN:
        links = [f"[{identifier.removeprefix('RH.2.')}](nodes/{identifier}.json)"
                 for _, identifier, fields in members if field in fields]
        content.append(f"| {field} | {', '.join(links)} | provenance: ai |")
    tagged = [n for n in scope if n.get("fields")]
    for n in tagged:
        fields = n["fields"]
        if len(fields) != len(set(fields)) or set(fields) - KOREAN.keys():
            raise ValueError(f"Check specialist assignments for {n['id']}")
    content.extend(["", "## Current Paper II scope", "",
                    f"**provenance: ai** Of {len(scope)} public, reduction and boundary-input nodes in Paper II, "
                    f"{len(tagged)} have specialist tags. This table includes tagged nodes already present above. "
                    "The two scopes overlap. Counts measure tagged nodes and carry no time or human-review judgment.",
                    "", "| Field | Distinct tagged nodes | Paper II nodes |", "|---|---:|---|"])
    for field in KOREAN:
        ids = [n["id"] for n in tagged if field in n["fields"]]
        links = ", ".join(f"[{i}](nodes/{i}.json)" for i in ids)
        content.append(f"| {field} | {len(ids)} | {links or '—'} |")
    missing = [n["id"] for n in scope if not n.get("fields")]
    content.extend(["", "**provenance: ai** Field assignment TODO: " + (
        ", ".join(f"[{i}](nodes/{i}.json)" for i in missing) if missing else "none") + "."])
    return "\n".join(content) + "\n"


def summary(members, scope, korean):
    tagged = [n for n in scope if n.get("fields")]
    current = Counter(f for n in tagged for f in n["fields"])
    current_terms = ", ".join(f"{label if korean else field} {current[field]}" for field, label in KOREAN.items())
    counts = Counter(field for _, _, fields in members for field in fields)
    if korean:
        terms = ", ".join(f"{label} {counts[field]}" for field, label in KOREAN.items())
        return (f"**필요 전문 분야 · provenance: ai** 2층 지도 {len(members)}개 노드에서 한 노드에 복수 분야를 "
                f"배정할 수 있다. 분야별 노드 수는 {terms}이다. 논문 II의 공개 진술·환원·경계 입력 {len(scope)}개 중 "
                f"{len(tagged)}개에 분야 태그가 있다. 이 범위에서는 {current_terms}이다. 두 집합은 겹친다. "
                "[노드별 분야표](../../skeleton/FIELDS.md)")
    terms = ", ".join(f"{field} {counts[field]}" for field in KOREAN)
    return (f"**Specialists needed · provenance: ai.** The {len(members)} second-layer nodes can each "
            f"require several fields. Node counts by field are {terms}. Across Paper II's {len(scope)} public, "
            f"reduction and boundary-input nodes, {len(tagged)} have field tags: {current_terms}. The scopes overlap. "
            "[Field assignments](../../skeleton/FIELDS.md)")


def outputs(root):
    members = read_map(root)
    scope = ordered_nodes(root)
    result = {root / "skeleton/FIELDS.md": field_map(members, scope)}
    for name, korean in [("FEASIBILITY.md", False), ("FEASIBILITY.ko.md", True)]:
        path = root / "docs/feasibility" / name
        current = path.read_text()
        if current.count(BEGIN) != 1 or current.count(END) != 1:
            raise ValueError(f"Expected a single specialist counts block in {path}")
        before, _, rest = current.partition(BEGIN)
        _, marker, after = rest.partition(END)
        if not marker:
            raise ValueError(f"Misordered specialist counts block in {path}")
        result[path] = before + BEGIN + "\n" + summary(members, scope, korean) + "\n" + END + after
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="report stale output without writing")
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    stale = []
    for path, result in outputs(args.root).items():
        if path.exists() and path.read_text() == result:
            continue
        if args.check:
            stale.append(str(path))
        else:
            path.write_text(result)
    if stale:
        print("Stale field counts in " + ", ".join(stale), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
