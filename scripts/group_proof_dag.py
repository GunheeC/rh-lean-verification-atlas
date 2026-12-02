#!/usr/bin/env python3
"""Propose connected reading units for the used New declarations of the five public results."""
import argparse
from collections import Counter, defaultdict, deque
import csv
import gzip
import hashlib
import json
from pathlib import Path
from statistics import median

from weekly_records import ROOT, json_text, read_json, write_atomic

ROOT_THEOREMS = ('riemannHypothesis', 'riemannZeta_eq_zero_re', 'LFunction_ne_zero_of_half_lt_re',
                 'LFunction_eq_zero_re', 'LFunction_eq_zero_re_of_isPrimitive')
GROUPING_DATE = '2026-12-02'


def read_graph(folder):
    """Keep only New and project-root vertices and the directed proof edges between them."""
    vertices = {}
    with gzip.open(folder / 'nodes.tsv.gz', 'rt', encoding='utf-8', newline='') as source:
        for row in csv.DictReader(source, delimiter='\t'):
            if row['folder'] in {'New', 'ProjectRoot'}:
                vertices[int(row['id'])] = row
    edges = defaultdict(set)
    with gzip.open(folder / 'edges.tsv.gz', 'rt', encoding='utf-8', newline='') as source:
        reader = csv.reader(source, delimiter='\t')
        header = next(reader)
        src, dst = header.index('src'), header.index('dst')
        for row in reader:
            parent = int(row[src])
            if parent in vertices:
                child = int(row[dst])
                if child in vertices and child != parent:
                    edges[parent].add(child)
    return vertices, edges


def anchor_index(root, vertices):
    by_name = defaultdict(list)
    for path in sorted((root / 'skeleton/nodes').glob('*.json')):
        node = read_json(path)
        for anchor in node['anchors'].get('G') or []:
            key = (anchor['path'], anchor['declaration'])
            by_name[key].append(node['id'])
    matches = {}
    for idx, row in vertices.items():
        path = row['source_file']
        if not path.startswith('grh/'):
            path = 'grh/' + path if path.startswith('src/') else 'grh/src/' + path
        ids = set()
        for name in {row['name'], row['user_name']}:
            ids.update(by_name.get((path, name), ()))
        if ids:
            matches[idx] = sorted(ids)
    return matches


def named(row):
    return row['kind'] == 'theorem' and row['named_source_theorem'].lower() in {'true', '1', 'yes'}


def rooted_forest(vertices, edges, anchors, roots):
    """Choose reproducible dependency paths. Every selected tree edge is an observed direct edge."""
    queue = deque(roots)
    parent = {v: None for v in roots}
    children = defaultdict(list)
    order, depth = [], dict.fromkeys(roots, 0)
    while queue:
        v = queue.popleft()
        order.append(v)
        for w in sorted(edges.get(v, ()), key=lambda i: (i not in anchors, vertices[i]['name'])):
            if w in parent:
                continue
            parent[w] = v
            children[v].append(w)
            depth[w] = 1 + depth[v]
            queue.append(w)
    missing = [v['name'] for i, v in vertices.items() if v['folder'] == 'New' and i not in parent]
    if missing:
        raise ValueError(f'{len(missing)} used New declarations lack a project path from the five public statements: {missing[:3]}')
    return order, parent, children, depth


def divide_targets(root, traversal, children, targets):
    """Pool unassigned descendants inside one rooted proof tree. Keep each theorem in one unit."""
    pending, groups = {}, []
    for v in reversed(traversal):
        carry = []
        for w in children[v]:
            carry += pending.pop(w)
            if len(carry) > 20:
                take = min(20, max(15, len(carry) - 10))
                groups.append(carry[:take])
                carry = carry[take:]
        if v in targets:
            carry.append(v)
        if len(carry) > 20:
            groups.append(carry[:15])
            carry = carry[15:]
        if len(carry) >= 15:
            groups.append(carry)
            carry = []
        pending[v] = carry
    tail = pending[root]
    if tail:
        # A short remainder may join a unit under this same public theorem when capacity permits.
        room = next((unit for unit in reversed(groups) if len(tail) < 10 and len(unit) + len(tail) <= 20), None)
        if room is not None:
            room.extend(tail)
        else:
            for donor in reversed(groups):
                give = min(max(0, len(donor) - 10), max(0, 10 - len(tail)))
                if give:
                    tail.extend(donor[-give:])
                    del donor[-give:]
                if len(tail) >= 10:
                    break
            groups.append(tail)
    return groups


def summary_row(groups):
    sizes = [len(g['theorems']) for g in groups]
    helpers = [len(g['helpers']) for g in groups]
    connectors = [1 + len(g['witness_edges']) - len(g['theorems']) - len(g['helpers']) for g in groups]
    return {'groups': len(groups), 'groups_10_to_20': sum(10 <= n <= 20 for n in sizes),
            'groups_1_to_9': sum(0 < n < 10 for n in sizes), 'groups_helpers_only': sizes.count(0),
            'source_theorems': sum(sizes), 'supplementary_declarations': sum(helpers),
            'median_helpers_per_group': median(helpers) if helpers else 0, 'max_helpers_per_group': max(helpers, default=0),
            'max_witness_only_connectors': max(connectors, default=0),
            'size_histogram': {str(k): v for k, v in sorted(Counter(sizes).items())},
            'groups_with_skeleton_anchor': sum(bool(g['skeleton_anchors']) for g in groups),
            'groups_with_owned_anchor': sum(bool(g['owned_skeleton_nodes']) for g in groups)}


def lca(a, b, parent, depth):
    while depth[a] > depth[b]:
        a = parent[a]
    while depth[b] > depth[a]:
        b = parent[b]
    while a != b:
        a, b = parent[a], parent[b]
    return a


def group_tree(root, order, vertices, parent, children, depth, anchors):
    targets = {v for v in order if vertices[v]['folder'] == 'New' and named(vertices[v])}
    new = {v for v in order if vertices[v]['folder'] == 'New'}
    if not new:
        return []
    units = divide_targets(root, order, children, targets) or [[]]
    if {i for unit in units for i in unit} != targets or sum(map(len, units)) != len(targets):
        raise ValueError('Named theorems must be assigned exactly once')
    owners = {v: j for j, unit in enumerate(units) for v in unit}
    if not owners:
        owners[root] = 0
    queue = deque(sorted(owners))
    # Assign helpers to the nearest target in this tree, breaking ties in stable vertex-ID order.
    while queue:
        v = queue.popleft()
        for adjacent in [parent[v], *children[v]]:
            if adjacent is not None and adjacent not in owners:
                owners[adjacent] = owners[v]
                queue.append(adjacent)
    helpers = [[] for _ in units]
    for v in sorted(new - targets):
        helpers[owners[v]].append(v)

    result = []
    for unit, supporting in zip(units, helpers):
        owned = sorted(unit + supporting)
        ancestor = owned[0]
        for v in owned[1:]:
            ancestor = lca(ancestor, v, parent, depth)
        # Choose a genuine statement above all owned members, even if their LCA is a definition.
        while ancestor != root and not named(vertices[ancestor]):
            ancestor = parent[ancestor]
        witness = {ancestor}
        for v in owned:
            while v not in witness:
                witness.add(v)
                v = parent[v]
        reason = None
        if not unit:
            reason = 'This public-root tree has no source-named New theorem.'
        elif len(unit) < 10:
            reason = 'Fewer than ten source-named New theorems remain in this public-root tree.'
        links = [[parent[v], v] for v in sorted(witness - {ancestor})]
        result.append(group_record(vertices, anchors, vertices[root]['name'], ancestor, unit, supporting, links, reason))
    return result


def group_record(vertices, anchors, public_root, ancestor, targets, helpers, links, reason=None):
    witness = {ancestor} | {v for _, v in links}
    aligns = defaultdict(list)
    for v in sorted(witness):
        for key in anchors.get(v, ()):
            aligns[key].append(v)
    owned_anchors = {key for v in targets + helpers for key in anchors.get(v, ())}
    return {'public_root': public_root, 'statement_parent': vertices[ancestor]['name'],
            'parent_id': ancestor, 'theorems': sorted(targets), 'helpers': sorted(helpers),
            'theorem_modules': dict(sorted(Counter(vertices[v]['module'] for v in targets).items())),
            'witness_edges': links, 'skeleton_anchors': dict(sorted(aligns.items())),
            'owned_skeleton_nodes': sorted(owned_anchors), **({'residual_reason': reason} if reason else {})}


def path_tree(start, edges):
    parent, distance, queue = {start: None}, {start: 0}, deque([start])
    while queue:
        v = queue.popleft()
        for w in sorted(edges.get(v, ())):
            if w not in parent:
                parent[w] = v
                distance[w] = distance[v] + 1
                queue.append(w)
    return parent, distance


def tree_links(parent, end):
    links = []
    while parent[end] is not None:
        links.append((parent[end], end))
        end = parent[end]
    return links


def join_short_units(groups, vertices, edges, roots, anchors):
    """Across overlapping root cones, merge only when a real statement reaches both existing parents."""
    if not any(len(g['theorems']) < 10 for g in groups):
        return
    root_paths = {r: path_tree(r, edges) for r in roots}
    for short in [g for g in groups if len(g['theorems']) < 10]:
        if not any(g is short for g in groups):
            continue
        a = short['parent_id']
        paths = {a: path_tree(a, edges), **root_paths}
        choices = []
        for i, g in enumerate(groups):
            b = g['parent_id']
            if g is short or not 10 <= len(g['theorems']) + len(short['theorems']) <= 20:
                continue
            for r, (_, distances) in paths.items():
                if a in distances and b in distances:
                    choices.append((distances[a] + distances[b], r != a, i, r))
        if not choices:
            short['residual_reason'] += ' No tested common statement reaches both this parent and a size-compatible candidate parent.'
            continue
        _, _, i, r = min(choices)
        previous = groups[i]
        directed = defaultdict(set)
        fixed, _ = paths[r]
        for src, dst in [*short['witness_edges'], *previous['witness_edges'],
                         *tree_links(fixed, a), *tree_links(fixed, previous['parent_id'])]:
            directed[src].add(dst)
        tree, _ = path_tree(r, directed)
        targets = previous['theorems'] + short['theorems']
        helpers = previous['helpers'] + short['helpers']
        links = set()
        for v in targets + helpers:
            links.update(tree_links(tree, v))
        public_root = short['public_root'] if r == a else vertices[r]['name']
        groups[i] = group_record(vertices, anchors, public_root, r, targets, helpers, sorted(links))
        groups.remove(short)


def partition(vertices, edges, anchors, roots):
    order, parent, children, depth = rooted_forest(vertices, edges, anchors, roots)
    by_root = defaultdict(list)
    origin = {}
    for v in order:
        origin[v] = v if parent[v] is None else origin[parent[v]]
        by_root[origin[v]].append(v)
    groups = []
    for root in roots:
        groups.extend(group_tree(root, by_root[root], vertices, parent, children, depth, anchors))
    join_short_units(groups, vertices, edges, roots, anchors)
    for k, group in enumerate(groups, 1):
        group['id'] = f'KH1-{k:04d}'
    assigned = [v for group in groups for v in group['theorems'] + group['helpers']]
    expected = {v for v, row in vertices.items() if row['folder'] == 'New'}
    if set(assigned) != expected or len(assigned) != len(expected):
        raise ValueError('Each used New declaration must belong to exactly one proposed unit')
    return groups


def proposal(root):
    folder = root / 'progress/proof_dag'
    vertices, edges = read_graph(folder)
    by_name = {row['name']: v for v, row in vertices.items()}
    roots = [by_name[name] for name in ROOT_THEOREMS]
    anchors = anchor_index(root, vertices)
    groups = partition(vertices, edges, anchors, roots)
    hashes = {}
    for name in ('nodes.tsv.gz', 'edges.tsv.gz'):
        with (folder / name).open('rb') as source:
            hashes[name] = hashlib.file_digest(source, 'sha256').hexdigest()
    return {'schema_version': 1, 'date': GROUPING_DATE, 'provenance': 'ai',
            'target': read_json(root / 'targets/targets.json')['targets']['G']['commit'],
            'source_folder': 'progress/proof_dag', 'source_sha256': hashes, 'public_roots': list(ROOT_THEOREMS),
            'method': [
                'IDs refer to the KH1 node table. Theorems are used New kernel theorems identified as explicitly named theorems or lemmas in the pinned source. All other used New declarations, including generated proofs, are helpers.',
                'From the five public statements, follow measured direct dependencies within New and the project root. Use shortest paths with stable root order. At each vertex, visit anchored G declarations first and break ties by declaration name.',
                'Within each directed tree pool unassigned theorem descendants bottom-up, close units near 15 targets and limit the size to 20. Merge or rebalance a short final remainder within the same public tree. Where root cones overlap, merge a small unit at a common statement only if directed measured paths reach both original parents. Residuals are reported separately.',
                'Each New declaration belongs to one proposed unit. Assign helpers to the nearest target on the undirected reading tree. Within a tree the statement parent is the closest source theorem at or above the common ancestor of all owned declarations, or the public theorem itself. A cross-tree join minimizes the sum of paths from a candidate common statement to both original parents.',
                'Witness edges follow actual parent-to-dependency edges from the statement parent to every member. Witness-only connectors may recur between units. They do not contribute repeatedly to the theorem or helper counts. Skeleton IDs name existing G anchors in the witness.',
                'The count measures this partition. Human readability and time remain to be judged. No proposed group creates a skeleton node or an owner decision.'],
            'summary': summary_row(groups), 'groups': groups}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    doc = proposal(ROOT)
    path = ROOT / 'skeleton/proposed_grouping.json'
    content = json_text(doc)
    if args.check:
        if path.read_text('utf-8') != content:
            parser.exit(1, 'Stale KH1 proposed grouping\n')
    else:
        write_atomic(path, content.encode('utf-8'))
    print('KH1 New grouping:', doc['summary'])


if __name__ == '__main__':
    main()
