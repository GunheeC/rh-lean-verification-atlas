"""Count distinct physical lines assigned to mathematical reading ranges in the pinned G tree."""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path

from skeleton_check import ROOT, read_json
from weekly_sources import read_blob


def intervals(lines):
    result = []
    for line in sorted(lines):
        if result and result[-1][1] + 1 == line:
            result[-1][1] = line
        else:
            result.append([line, line])
    return result


def summarize(size, ranges):
    by_status = defaultdict(set)
    for uid, status, first, last in ranges:
        if not 1 <= first <= last <= size:
            raise ValueError(f"{uid}: invalid reading range {first}-{last} of {size}")
        by_status[status].update(range(first, last + 1))
    explained = by_status['drafted'] | by_status['judged']
    partial = by_status['open'] - explained
    assigned = set().union(*by_status.values())
    return dict(assigned=len(assigned), drafted=len(explained), open_only=len(partial),
                statement_only=len(assigned - explained - partial),
                unassigned=intervals(set(range(1, size+1)) - assigned))


def outputs(root, checkout):
    expected = read_json(root / 'progress/feasibility_inputs.json')['reduction_files']
    catalog = read_json(root / 'skeleton/evidence/statements.json')
    target = read_json(root / 'targets/targets.json')['targets']['G']
    pin = target['commit']
    if catalog['pins']['G'] != pin:
        raise ValueError('Statement catalog has a different G revision')
    output = root / 'skeleton/evidence/reduction_coverage.json'
    cached = read_json(output)['files'] if output.exists() else {}
    ranges = {path: [] for path in expected}
    counts = Counter()
    for path in sorted((root / 'skeleton/nodes').glob('*.json')):
        node = read_json(path)
        if node.get('reading_ranges'):
            counts[node['status']] += 1
        for span in node.get('reading_ranges', []):
            ranges[span['path']].append((node['id'], node['status'], span['line_start'], span['line_end']))
    files = {}
    rows = []
    totals = Counter()
    for path, assigned in ranges.items():
        digest = catalog['files'][path]['sha256']
        if checkout:
            raw = read_blob(checkout, pin, path, {})
            if hashlib.sha256(raw).hexdigest() != digest:
                raise ValueError(f'{path}: source differs from statement evidence')
            size = len(raw.splitlines())
        else:
            size = cached[path]['lines']
        result = summarize(size, assigned)
        files[path] = dict(lines=size, sha256=digest, **result)
        totals.update({k: v for k,v in files[path].items() if isinstance(v, int)})
        gaps = ', '.join(f'{a}–{b}' if a != b else str(a) for a,b in result['unassigned']) or '—'
        rows.append(f"| {path.removeprefix('grh/src/New/Reduction/')} | {size} | {result['drafted']} | {result['open_only']} | {result['statement_only']} | {gaps} |")
    if totals['lines'] != 6153 or len(files) != 17:
        raise ValueError('Reduction census differs from the fixed 17-file / 6,153-line scope')
    data = dict(provenance='ai', target=pin, totals=dict(totals), attributed_nodes=dict(counts), files=files)
    md = ['# Reduction reading coverage', '', 'provenance: ai', '',
          f"The union of the node reading ranges covers **{totals['assigned']:,} of {totals['lines']:,}** physical lines in G at `{pin}`. Imports, comments and spacing count in the denominator. A range credits the source passage addressed by a draft, including intervening formatting. Owner judgments and reading time have separate records. [provenance: ai]", '',
          'A line appearing in multiple nodes counts once. The columns give precedence to drafted or judged text, then open text, then statement-only text. An open range has an explicit outstanding obligation. Unassigned intervals are shown inclusively. Each node’s `reading_ranges` field gives the underlying attribution. [provenance: ai]', '',
          '| File | Lines | Drafted | Open only | Statement only | Unassigned lines |', '|---|---:|---:|---:|---:|---|', *rows, '']
    return {output: json.dumps(data, indent=2, ensure_ascii=False)+'\n',
            output.with_suffix('.md'): '\n'.join(md)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--g', type=Path)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    for path, content in outputs(ROOT, args.g).items():
        if args.check:
            if path.read_text() != content:
                raise SystemExit(f'Stale Reduction coverage: {path.name}')
        else:
            path.write_text(content)


if __name__ == '__main__':
    main()
