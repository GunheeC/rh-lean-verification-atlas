#!/usr/bin/env python3
"""Render the live mathematical skeleton in both reading languages."""
import argparse
from hashlib import sha256
from html import escape
import json
import re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
ROUTE_LABELS = {"same-strategy": ("Same strategy", "같은 전략"), "variant": ("Variant", "다른 전개"),
                "bypass": ("Bypass", "우회")}


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def anchor_url(targets, edition, anchor, span=None):
    pin = targets["G" if edition == "G-compact" else edition]
    span = span or anchor
    start, end = span["line_start"], span["line_end"]
    return (f'{pin["repository"]}/blob/{pin["commit"]}/{quote(anchor["path"])}'
            f'#L{start}' + (f'-L{end}' if end != start else ''))


def source_links(root):
    targets = read(root / "targets/targets.json")["targets"]
    nodes = [read(path) for path in (root / "skeleton/nodes").glob("*.json")]
    anchors = {anchor_url(targets, ed, a) for node in nodes
               for ed, entries in node["anchors"].items() for a in entries or []}
    anchors.update(anchor_url(targets, ed, a, a["proof_span"])
                   for node in nodes for ed, entries in node["anchors"].items()
                   for a in entries or [] if a.get("proof_span"))
    return anchors | {n["leaf"]["url"] for n in nodes if n.get("leaf") and n["leaf"]["url"]}


def compact_signature(catalog, anchor):
    matches = [row["statement"] for row in catalog["files"][anchor["path"]]["declarations"]
               if all(row[k] == anchor[k] for k in ("declaration", "line_start", "line_end", "end_column"))
               and sha256(row["statement"].encode()).hexdigest() == anchor["statement_sha256"]]
    if len(matches) != 1:
        raise ValueError(f"Missing or stale compact signature for {anchor['declaration']}")
    return matches[0]


def render(edition):
    from build_site import page_layout
    root = edition.root
    targets = read(root / "targets/targets.json")["targets"]
    def node_order(path):
        return [int(token) if token.isdigit() else token for token in re.split(r"(\d+)", path.stem)]
    nodes = [read(path) for path in sorted((root / "skeleton/nodes").glob("*.json"), key=node_order)]
    if not nodes:
        raise ValueError("No skeleton nodes to render")
    by_id = {n["id"]: n for n in nodes}
    compact_parents = {child: n["id"] for n in nodes for child in n["alt_proofs"]
                       if by_id[child]["anchors"].get("G-compact") and not by_id[child]["anchors"].get("G")}
    catalog = read(root / "skeleton/evidence/statements.json") if compact_parents else {}
    output = {}
    for ko in (False, True):
        title = "주간 수학 블루프린트" if ko else "Weekly mathematical blueprint"
        path = Path("blueprint", "index.ko.html" if ko else "index.html")
        other = "index.html" if ko else "index.ko.html"
        body = [f'<h1>{title}</h1><p><a href="{other}">' + ('English' if ko else '한국어') + '</a></p>']
        body.append('<p>' + ('노드의 수학적 진술과 판본별 Lean 대응을 따로 읽을 수 있다. 각 단락에는 작성자가 표시된다.'
                              if ko else 'Read each mathematical statement alongside its edition-specific Lean anchors. Each paragraph identifies its author.') + '</p>')
        reference = '출처와 판정 기록 방식' if ko else 'Source and verdict records'
        legacy = '기존 단위·단계 대응표' if ko else 'Legacy unit and step map'
        body.append(f'<p><a href="../skeleton/evidence/index.html">{reference}</a> · '
                    f'<a href="../skeleton/legacy_map.json">{legacy}</a></p>')
        if compact_parents:
            overview = '압축판의 다른 논증 · 25개 노드 대조표' if ko else 'Alternative arguments in G-compact · 25-node comparison'
            body.append(f'<p><a href="../skeleton/evidence/compact_routes.html">{overview}</a> · provenance: ai</p>')
        def link(uid):
            return f'<a href="#{escape(uid, quote=True)}">{escape(uid)}</a>'
        groups = [("RH.1", "환원" if ko else "Reduction"),
                  ("RH.2.A", "Theorem A"), ("RH.2.B", "Theorem B"),
                  ("RH.2.C", "Theorem C"), ("RH.2.T", "꼬임" if ko else "Twist")]
        body.append('<p><a href="../skeleton/FIELDS.html">' + ('검토에 필요한 분야' if ko else 'Specialist fields') + '</a></p>')
        body.append('<nav aria-label="Nodes">' + ' · '.join(link(n['id']) for n in nodes if not n.get('parent')) + '</nav>')
        for group, label in groups:
            members = [n for n in nodes if n['id'].startswith(group + '.')]
            if members:
                items = ''.join('<li>' + link(n['id']) + ' · ' + escape(n['title_ko' if ko else 'title']) + '</li>' for n in members)
                body.append(f'<details><summary>{label} ({len(members)})</summary><ul>{items}</ul></details>')
        for node in nodes:
            uid = node["id"]
            src = Path("skeleton/nodes", uid + ".json")
            edition.pages[src] = path  # Resolve relative links written in node Markdown.
            name = node["title_ko" if ko else "title"]
            status_labels = {"statement-only": "진술 초안", "drafted": "증명 초안", "open": "미해결 증명 경계 (open)", "judged": "사람 판정 기록"}
            status = status_labels[node["status"]] if ko else node["status"]
            body.append(f'<section id="{escape(uid)}"><h2>{escape(uid)} · {escape(name)}</h2><p>{escape(status)}</p>')
            if uid in compact_parents:
                parent = compact_parents[uid]
                lead = ('G-compact의 논증. G에서 읽는 식이나 보조정리와의 관계 및 어느 경로를 먼저 읽을지는 아래 판본 대조에 설명한다.'
                        if ko else 'This is an argument in G-compact. The comparison below identifies the step it replaces or bypasses and proposes a reading order.')
                body.append('<p>' + lead + ' · ' + link(parent) + ' · provenance: ai</p>')
            for field, label in [('statement_md', '진술' if ko else 'Statement'), ('proof_md', '증명' if ko else 'Proof'),
                                 ('edition_notes_md', '판본 대조와 출처' if ko else 'Edition comparisons and sources')]:
                key = field + '_ko' if ko and node.get(field + '_ko') else field
                if field == 'proof_md' and node['status'] == 'open':
                    label = '열린 손증명 과제' if ko else 'Open obligations for the hand proof'
                if field == 'edition_notes_md' and uid in compact_parents:
                    label = '판본 차이와 읽기 제안' if ko else 'Edition differences and proposed reading'
                if field == 'edition_notes_md' and not node.get(key):
                    continue
                body.append(f'<h3>{label}</h3>')
                if not node.get(key):
                    body.append('<p>' + ('증명 초안을 기다리고 있다.' if ko else 'Awaiting a written proof.') + '</p>')
                    continue
                authors = {p["paragraph"]: p for p in node["provenance"] if p["field"] == key}
                for number, paragraph in enumerate(re.split(r"\n\s*\n", node[key].strip()), 1):
                    p = authors[number]
                    body.append(f'<p>{edition.inline(src, paragraph)}</p><small>{number} · provenance: {escape(p["kind"])} · {escape(p["author"])}</small>')
            if node.get('parent'):
                body.append('<p>' + ('상위 노드' if ko else 'Parent') + ' · ' + link(node['parent']) + '</p>')
            if node.get('fields'):
                body.append('<p>' + ('검토 분야' if ko else 'Specialist fields') + ' · ' + escape(', '.join(node['fields'])) + '</p>')
            if node.get('machine_computation'):
                body.append('<p><code>machine_computation: true</code> · ' + ('원문에서 식별한 계산. 커널 실측 대기.' if ko else 'Computation identified in source. Kernel measurement pending.') + '</p>')
            if node.get('leaf'):
                leaf = node['leaf']
                ref = escape(leaf['reference'])
                kind = leaf['kind']
                if kind == 'project-proof':
                    kind = '프로젝트 자체 증명 · 문헌 대응 미확인' if ko else 'Project proof · literature correspondence unverified'
                    if leaf['reference'] == 'project proof; literature correspondence unverified':
                        ref = '고정 원문' if ko else 'Pinned source'
                if leaf.get('url'):
                    ref = f'<a href="{escape(leaf["url"], quote=True)}">{ref}</a>'
                body.append(f'<p>{escape(kind)} · {ref}</p>')
            if node["children"]:
                label = '하위 노드' if ko else 'Inputs'
                body.append(f'<p>{label} · ' + ', '.join(link(i) for i in node["children"]) + '</p>')
            if node["alt_proofs"]:
                label = '다른 논증과 적용 범위' if ko else 'Alternative routes and their scope'
                body.append(f'<h3>{label}</h3>')
                relation = node.get("compact_route_relation")
                if relation:
                    label = ROUTE_LABELS[relation][1 if ko else 0]
                    direct = bool(node["anchors"].get("G-compact"))
                    direct_label = (('이 G 노드에 직접 대응시킨 압축판 선언이 있다.' if direct else '이 G 노드에 직접 대응시킨 압축판 선언은 미확인이다.')
                                    if ko else ('A compact declaration is entered directly on this G node.' if direct else
                                                'A direct compact declaration for this G statement remains unidentified.'))
                    body.append(f'<p>{label} · {direct_label} · provenance: ai</p>')
                body.append('<ul>')
                for child in node["alt_proofs"]:
                    name = by_id[child]["title_ko" if ko else "title"]
                    body.append('<li>' + link(child) + ' · ' + escape(name) + '</li>')
                body.append('</ul><p>' + ('각 가지에서 두 판본이 공유하는 결론과 서로 다른 가정을 확인한다. 이 연결은 사람 판정을 기록하지 않는다.'
                    if ko else 'Read each branch for the common conclusion and the hypotheses specific to each edition. This link carries no human verdict.')
                    + ' · provenance: ai</p>')
            body.append('<h3>' + ('판본별 Lean 대응' if ko else 'Edition anchors') + '</h3>')
            for ed, anchors in node["anchors"].items():
                body.append(f'<h4>{escape(ed)}</h4>')
                if anchors is None:
                    body.append(f'<p>{escape(node["anchor_todos"][ed])}</p>')
                    continue
                body.append('<ul>')
                for a in anchors:
                    url = escape(anchor_url(targets, ed, a), quote=True)
                    loc = f'{a["path"]}:{a["line_start"]}–{a["line_end"]}'
                    role = f' · {escape(a["role"])}' if a.get("role") else ''
                    hashes = f'SHA-256 <code>{escape(a["statement_sha256"])}</code>'
                    if a.get('proof_span'):
                        span = a['proof_span']
                        body_url = escape(anchor_url(targets, ed, a, span), quote=True)
                        body_loc = f'{a["path"]}:{span["line_start"]}–{span["line_end"]}'
                        details = (f'<a href="{body_url}">{escape(body_loc)}</a> · {("선언부" if ko else "signature")} '
                                   f'<a href="{url}">{escape(loc)}</a>')
                        hashes = (f'{("증명 구간" if ko else "Proof span")} SHA-256 <code>{escape(span["sha256"])}</code>'
                                  f'<br>{("선언부" if ko else "Signature")} {hashes}')
                    else:
                        details = f'<a href="{url}">{escape(loc)}</a>'
                    excerpt = ''
                    if uid in compact_parents and ed == "G-compact":
                        label = '고정한 압축판 선언부' if ko else 'Pinned compact signature'
                        excerpt = (f'<details><summary>{label} · provenance: ai</summary><pre><code>'
                                   + escape(compact_signature(catalog, a)) + '</code></pre></details>')
                    body.append(f'<li><code>{escape(a["declaration"])}</code>{role} · {details}'
                                f'<br><small>{hashes}</small>{excerpt}</li>')
                body.append('</ul>')
            math_count, anchor_count = len(node['math_verdicts']), len(node['anchor_verdicts'])
            body.append(f'<p>수학 판정 {math_count}건 · 판본 대응 판정 {anchor_count}건</p>' if ko else
                        f'<p>Mathematical verdicts: {math_count} · Edition-anchor verdicts: {anchor_count}</p>')
            for scope in ("math_verdicts", "anchor_verdicts"):
                for row in node[scope]:
                    label = row.get("edition", "수학" if ko else "Mathematics")
                    body.append(f'<p>{escape(label)} · {escape(row["date"])} · {escape(row["judge"])} · '
                                f'{escape(row["verdict"])} · <code>{escape(row["owner_commit"])}</code></p>')
            body.append('</section>')
            del edition.pages[src]
        html = '\n'.join(body)
        output[path] = page_layout(path, title, html, lang='ko' if ko else 'en', math='class="math' in html).encode()
    return output


def main():
    from build_site import Edition
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args()
    site = args.root / "site"
    files = render(Edition(args.root))
    for path, data in files.items():
        dest = site / path
        if dest.is_file() and dest.read_bytes() == data:
            continue
        if args.check:
            parser.exit(1, f"Stale weekly blueprint: {path}\n")
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
    print(f"{len(files)} blueprint pages {'checked' if args.check else 'rendered'}")


if __name__ == "__main__":
    main()
