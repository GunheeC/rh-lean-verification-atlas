"""Build the weekly human-verification measurements and gate table from dated evidence."""
import argparse
from collections import defaultdict
from datetime import date, timedelta
from math import ceil
from pathlib import Path
from statistics import median

from group_proof_dag import GROUPING_DATE, summary_row
from signoff_records import folded, require
from weekly_records import (OWNER, ROOT, chat_date, complete_submissions, fingerprint, get_metas, iso_date,
                            json_text, load_records, read_json, write_atomic)

BASELINE = '2026-12-01'
BASELINE_NEW_ESTIMATE = 500
LIB_ESTIMATE = 300
INSUFFICIENT = 'insufficient data'
TOP_LINKS = {'RH.0': ['RH.1'], 'RH.1': ['RH.2'], 'RH.2': ['RH.2.A', 'RH.2.B', 'RH.2.C'],
             'RH.2.A': [], 'RH.2.B': [], 'RH.2.C': ['RH.2.T'], 'RH.2.T': []}
SPECIALTIES = {'automorphic forms', 'Galois representations'}
CENSUS_SHA256 = {'72fead102f663d5c7a407964a13dc0cf9d977207':
                 '0682daeb89ab9da5483b2ee63b407261dbd4a824e5c3f22e3f25c4bf919b825f'}


def week_of(day):
    y, w, _ = day.isocalendar()
    return f'{y}-W{w:02d}'


def hours(minutes):
    return round(minutes / 60, 6)


def projection(day, judged, node_minutes, matched, lib_minutes, eight_week_minutes, new_total=BASELINE_NEW_ESTIMATE):
    """Use unrounded observations for both the nominal and the 30%-reserve forecasts."""
    missing = []
    if len(node_minutes) < 10:
        missing.append('fewer than 10 timed judged nodes')
    if matched < LIB_ESTIMATE and not lib_minutes:
        missing.append('no timed Lib matches')
    if not eight_week_minutes:
        missing.append('no hours in the eight-week window')
    result = {'year': INSUFFICIENT, 'year_with_30_percent_margin': INSUFFICIENT,
              'remaining_hours': None, 'weekly_hours_last_8_weeks': hours(eight_week_minutes / 8),
              'annual_working_weeks': 46, 'missing': missing}
    if missing:
        return result
    remaining = (max(0, new_total - judged) * median(node_minutes) * 1.33
                 + max(0, LIB_ESTIMATE - matched) * (median(lib_minutes) if lib_minutes else 0)) / 60
    years = remaining / (eight_week_minutes / 60 / 8 * 46)
    def finish_year(multiplier):
        # Use the mean Gregorian year. Very slow measured rates can extend past year 9999.
        days = ceil(years * multiplier * 365.2425)
        if days > (date.max - day).days:
            return day.year + ceil(years * multiplier)
        return (day + timedelta(days=days)).year
    return {**result, 'remaining_hours': round(remaining, 6), 'year': finish_year(1),
            'year_with_30_percent_margin': finish_year(1.30)}


def judge_name(judge):
    require(isinstance(judge, str) and bool(judge.strip()), 'Missing judge identity')
    return OWNER['name'] if folded(judge) in {folded(OWNER['name']), 'gunheec'} else ' '.join(judge.split())


def event(events, key, judge, when, minutes):
    iso_date(when)
    judge = judge_name(judge)
    require(minutes is None or type(minutes) is int and minutes >= 0, 'Invalid logged minutes')
    row = {'judge': judge, 'date': when, 'minutes': minutes}
    require(key not in events or events[key] == row, f'Conflicting time receipt {key}')
    events[key] = row


def weekly_events(root, metas, as_of):
    receipts = load_records(root, metas)
    records = complete_submissions(root, receipts)
    require(len(records) == len(receipts), 'Incomplete weekly owner receipt set')
    return form_readings(records, as_of)


def form_readings(records, as_of):
    """In a revised form each step reports the total for its reading so far."""
    events, aliases, first_receipt = {}, {}, {}
    for _, r in records:  # validator sorts by owner date and receipt sequence
        if r['date'] > as_of:
            continue
        for step, row in r['rows'].items():
            ref = f"{r['form_sha256']}/{step}"
            judge = judge_name(r['reader']['name'])
            reading = (r['week'], step, r['step_sha256'][step], judge)
            key = first_receipt.setdefault(reading, ref)
            minutes = row.get('time_minutes')
            aliases[ref] = {'key': key, 'judge': judge, 'date': r['date'], 'minutes': minutes,
                            'attempted': row['verdict'] != 'not-attempted' or bool(minutes)}
            if row['verdict'] == 'not-attempted' and not minutes:
                events.pop(key, None)
                continue
            previous = events.pop(key, None)
            stamp = previous['date'] if previous is not None else r['date']
            if previous and previous['minutes'] is None and minutes is not None:
                stamp = r['date']
            event(events, key, judge, stamp, minutes)
    return events, aliases


def measured_editions(root, inputs):
    pins = read_json(root / 'targets/targets.json')['targets']
    original = read_json(root / 'progress/source_inventory.json')
    require(original['source_commit'] == pins['O']['commit'], 'O size belongs to a different pin')
    registered = {k: inputs[k] for k in ('reduction_files', 'compact_census')}
    require(fingerprint(registered) == CENSUS_SHA256.get(pins['G']['commit']),
            'Reduction or compact census differs from the pinned source measurement')
    compact = inputs['compact_census']
    require(compact['commit'] == pins['G']['commit'], 'Compact size belongs to a different pin')
    readable = pins['G']['measured_source'].values()
    return {'O': {'commit': pins['O']['commit'], 'files': original['source_files'],
                  'physical_lines': original['source_lines'], 'code_lines': None},
            'G': {'commit': pins['G']['commit'],
                  **{k: sum(v[k] for v in readable) for k in ('files', 'physical_lines', 'code_lines')}},
            'G-compact': dict(compact)}


def owner_declarations(rows, as_of):
    """Profiles, matches and the full Reduction map require a dated owner transcription."""
    for row in sorted(rows, key=lambda r: r['date']):
        day = chat_date(row['source'])
        require(row['date'] == day, 'Owner source date mismatch')
        if day <= as_of:
            yield row


def grouping_evidence(root, as_of):
    """The dated baseline applies until the pinned five-statement graph has been measured."""
    baseline = {'date': BASELINE, 'new_nodes': BASELINE_NEW_ESTIMATE}
    if as_of < GROUPING_DATE:
        return {'basis': 'planning assumption', 'date': BASELINE, 'groups': BASELINE_NEW_ESTIMATE,
                'baseline': baseline}
    proposal = read_json(root / 'skeleton/proposed_grouping.json')
    target = read_json(root / 'targets/targets.json')['targets']['G']['commit']
    require(proposal['date'] == GROUPING_DATE and proposal['target'] == target, 'KH1 grouping date or target mismatch')
    counts = summary_row(proposal['groups'])
    require(counts == proposal['summary'] and counts['groups'] > 0,
            'KH1 grouping totals must match its nonempty proposal')
    return {'basis': 'KH1 proposed grouping', 'date': proposal['date'], 'target': target,
            'baseline': baseline, **counts}


def summarize(day, nodes, events, judgment, inputs, aliases=None, grouping=None):
    """All input time receipts are validated on intake. Node links never multiply time."""
    as_of = day.isoformat()
    monday = day - timedelta(days=day.weekday())
    four_start = (monday - timedelta(weeks=3)).isoformat()
    eight_start = (monday - timedelta(weeks=7)).isoformat()
    by_judge = defaultdict(lambda: {'week_minutes': 0, 'cumulative_minutes': 0})
    active = set()
    eight_week_minutes = 0
    logged = {key: r for key, r in events.items() if r['date'] <= as_of}
    for r in logged.values():
        judge = r['judge']
        if r['date'] >= four_start:
            active.add(judge)
        if r['minutes'] is not None:
            by_judge[judge]['cumulative_minutes'] += r['minutes']
            if r['date'] >= monday.isoformat():
                by_judge[judge]['week_minutes'] += r['minutes']
            if r['date'] >= eight_start:
                eight_week_minutes += r['minutes']
    # The projection's 1.33 explicitly prices repeated independent judgements.
    # Each node contributes at most one timed, accepted reading to the median.
    current = {node_id: timing for node_id, timing in judgment.items() if node_id in nodes}
    node_minutes = [logged[k]['minutes'] for k in current.values()
                    if k is not None and k in logged and logged[k]['minutes'] is not None]
    unjudged = [n for i, n in nodes.items() if i not in current]
    open_nodes = sum(n.get('status') == 'open' for n in unjudged)
    drafted = sum(bool(n.get('proof_md') or n.get('proof_md_ko')) for n in unjudged if n.get('status') != 'open')
    profiles = {}
    names = {}
    for p in owner_declarations(inputs['judge_profiles'], as_of):
        require(type(p['regular']) is bool and isinstance(p['specialties'], list)
                and all(isinstance(field, str) and field.strip() for field in p['specialties']), 'Invalid judge profile')
        profiles[judge_name(p['judge'])] = p
    for name in set(profiles) | {r['judge'] for r in logged.values()}:
        identity = folded(name)
        require(names.get(identity, name) == name, 'Use a consistent spelling for the same judge')
        names[identity] = name
    specialists = sorted(j for j in active if profiles.get(j, {}).get('specialties'))
    regular = sorted(j for j in active if j != OWNER['name'] and profiles.get(j, {}).get('regular') is True)
    relevant = sorted(j for j in regular if SPECIALTIES.intersection(profiles[j]['specialties']))
    lib_costs = []
    matched = set()
    used_receipts = set()
    for match in owner_declarations(inputs['lib_matches'], as_of):
        unit, ref = match['unit'], match['receipt']
        linked = (aliases or {}).get(ref)
        key = linked['key'] if linked else ref
        require(not linked or linked['attempted'] and linked['date'] <= match['date'],
                'Lib match requires an attempted reading recorded by its date')
        require(unit and match['citation'].strip() and key in events and
                events[key]['date'] <= match['date'], 'Lib match needs a cited source and dated time receipt')
        require(unit not in matched and key not in used_receipts and key not in current.values(),
                'Count each Lib unit and each attributed timing once')
        matched.add(unit)
        used_receipts.add(key)
        if logged[key]['minutes'] is not None:
            lib_costs.append(logged[key]['minutes'])
    top = all(i in nodes and set(children) <= set(nodes[i]['children']) and nodes[i]['statement_md'].strip()
              and nodes[i]['anchors'].get('G') for i, children in TOP_LINKS.items())
    scope = list(owner_declarations([inputs['reduction_scope']], as_of)) if inputs['reduction_scope'] else []
    covered = scope[0]['files'] if scope else {}
    require(set(covered) <= set(inputs['reduction_files']), 'Unknown Reduction source file')
    complete = bool(covered) and set(covered) == set(inputs['reduction_files']) and all(
        ids and set(ids) <= current.keys() for ids in covered.values())
    new_total = grouping['groups'] if grouping else BASELINE_NEW_ESTIMATE
    forecast = projection(day, len(current), node_minutes, len(matched), lib_costs, eight_week_minutes, new_total)
    judge_hours = {j: {'week': hours(r['week_minutes']), 'cumulative': hours(r['cumulative_minutes'])}
                   for j, r in sorted(by_judge.items())}
    return {'week': week_of(day), 'as_of': as_of,
            'nodes': {'total': len(nodes), 'statement_only': len(unjudged) - drafted - open_nodes,
                      'drafted': drafted, 'open': open_nodes, 'judged': len(current), 'timed_judged': len(node_minutes)},
            'human_hours': {'week': hours(sum(r['week_minutes'] for r in by_judge.values())),
                            'cumulative': hours(sum(r['cumulative_minutes'] for r in by_judge.values())),
                            'by_judge': judge_hours},
            'median_hours_per_judged_node': hours(median(node_minutes)) if len(node_minutes) >= 10 else None,
            'active_judges_last_4_weeks': {'judges': sorted(active), 'specialists': specialists,
                                           'regular_nonowners': regular, 'regular_relevant_specialists': relevant},
            'lib': {'matched': len(matched), 'estimated_total': LIB_ESTIMATE,
                    'median_hours': hours(median(lib_costs)) if lib_costs else None},
            'new_nodes_estimated_total': new_total, 'projection': forecast,
            **({'new_workload_basis': grouping} if grouping else {}),
            'gates': {'G1': {'top_three_layers': bool(top), 'ten_timed_judged_nodes': len(node_minutes) >= 10,
                             'twenty_lib_matches': len(matched) >= 20, 'measured_node_median': len(node_minutes) >= 10},
                      'G2': {'all_reduction_judged': complete, 'three_regular_nonowners': len(regular) >= 3,
                             'one_relevant_specialist': bool(relevant), 'finish_by_2036_with_margin':
                             isinstance(forecast['year_with_30_percent_margin'], int) and
                             forecast['year_with_30_percent_margin'] <= 2036}}}


def machine_evidence(root, metas, as_of):
    from kernel_week import latest_k1, weekly_kernel
    from machine_monthly import monthly_records
    from weekly_machine import machine_record
    monthly = [r for r in monthly_records(root) if r['completed_at'][:10] <= as_of]
    last = monthly[-1] if monthly else None
    k1 = latest_k1(root, as_of, monthly)
    out = {}
    for week, meta in sorted(metas.items()):
        folder = root / 'weekly' / week
        brief = {'edition_sha256': meta['edition_sha256'], 'm0': 'no receipt',
                 'm1': 'no receipt', 'm2': 'not-run'}
        if (folder / 'machine.json').is_file():
            rec = machine_record(folder, meta)
            for key, date_field in [('m0', 'checked_at'), ('m1', 'date')]:
                item = rec[key]
                stamp = item[date_field]
                if stamp and stamp[:10] > as_of:
                    continue
                brief[key] = item['status']
                if stamp:
                    brief[key + '_date'] = stamp[:10]
                if item.get('reason'):
                    brief[key + '_reason'] = item['reason']
            if brief['m1'] == 'passed':
                brief['m1_modules'] = rec['m1']['modules']
            if not last and rec['m2'].get('reason'):
                brief['m2_reason'] = rec['m2']['reason']
        kernel = folder / 'kernel.json'
        if kernel.exists():
            k = read_json(kernel)
            if k['as_of'] <= as_of:
                require(k == weekly_kernel(folder, k['as_of']), f'{week}: stale K1/K2 ledger')
                brief.update({'k1': k['k1'], 'k2': k['k2']})
        if last:
            brief.update({'m2': last['status'], 'm2_date': last['date']})
        if k1['measured_at']:
            brief['k1'] = k1
        out[week] = brief
    return out


def indicator_rows(snapshot, language='en'):
    ko = language == 'ko'
    n = {'open': 0, **snapshot['nodes']}  # Older snapshots predate the open-boundary status.
    h = snapshot['human_hours']
    a, lib, f = snapshot['active_judges_last_4_weeks'], snapshot['lib'], snapshot['projection']
    med = snapshot['median_hours_per_judged_node']
    no_data = '자료 부족' if ko else INSUFFICIENT
    by = ', '.join(f"{j} {v['week']:g}/{v['cumulative']:g}" for j, v in h['by_judge'].items())
    rows = [
        ('골격 노드 (전체 / 진술만 / 초안 / 미해결 / 사람 판정)' if ko else 'Nodes (total / statement only / drafted / open / judged)',
         ' / '.join(str(n[k]) for k in ('total', 'statement_only', 'drafted', 'open', 'judged'))),
        ('사람 시간 (주간 / 누적)' if ko else 'Logged human hours (week / cumulative)',
         f"{h['week']:g} / {h['cumulative']:g}" + (f' ({by})' if by else '')),
        ('판정 노드당 중앙 시간' if ko else 'Median hours per judged node', no_data if med is None else f'{med:g}'),
        ('최근 4주 판정자 / 전공자' if ko else 'Active judges / specialists (4 weeks)',
         f"{len(a['judges'])} / {len(a['specialists'])}"),
        ('Lib 대조 / 추정' if ko else 'Matched / estimated Lib units', f"{lib['matched']} / {lib['estimated_total']}"),
        ('예상 완료 연도' if ko else 'Projected finish year', no_data if f['year'] == INSUFFICIENT else str(f['year']))]
    size = snapshot.get('new_workload_basis', {})
    if size.get('basis') == 'KH1 proposed grouping':
        rows.append(('KH1 제안 단위 (전체 / 정리 10–20개 / 정리 1–9개 / 보조 선언만)' if ko else
                     'KH1 proposed units (all / 10–20 theorems / 1–9 theorems / helpers only)',
                     ' / '.join(str(size[k]) for k in ('groups', 'groups_10_to_20', 'groups_1_to_9',
                                                       'groups_helpers_only'))))
    if 'compact_comparison_nodes' in snapshot:
        rows.append(('전체에 포함된 압축판 비교 노드' if ko else 'Compact-only comparison nodes within the total',
                     str(snapshot['compact_comparison_nodes'])))
    for edition, data in snapshot['editions'].items():
        size = (f"{data['files']:,}파일 · 물리 {data['physical_lines']:,}줄" if ko else
                f"{data['files']:,} files · {data['physical_lines']:,} physical lines")
        if data['code_lines'] is not None:
            size += f" · 코드 {data['code_lines']:,}줄" if ko else f" · {data['code_lines']:,} code lines"
        rows.append((edition, data['commit'][:8] + ' · ' + size))
    for week, record in sorted(snapshot['machine'].items()):
        values = [k.upper() + ' ' + record[k] for k in ('m0', 'm1', 'm2')]
        values.extend(k.upper() + ' ' + record[k]['status'] for k in ('k1', 'k2') if k in record)
        rows.append((week + (' 기계 검사' if ko else ' machine checks'), ' · '.join(values)))
    return rows


GATE_LABELS = {'top_three_layers': 'Three top layers have statements, readable-edition anchors and links',
               'ten_timed_judged_nodes': 'At least 10 mathematically judged nodes with recorded time',
               'twenty_lib_matches': 'At least 20 matched Lib units',
               'measured_node_median': 'Median hours per judged node measured',
               'all_reduction_judged': 'Owner-scoped Reduction inventory fully covered by mathematically judged nodes',
               'three_regular_nonowners': 'At least three active regular participants other than the owner',
               'one_relevant_specialist': 'At least one of those participants specializes in automorphic forms or Galois representations',
               'finish_by_2036_with_margin': 'Measured finish by 2036 with a 30% workload reserve'}


def gates_markdown(weeks):
    s = weeks[-1]
    lines = ['# Ten-year feasibility gates', '', f"Evidence through {s['as_of']} ({s['week']}).",
             '', 'The programme is measuring feasibility. A ten-year claim requires G2 to pass.',
             '[Method and assumptions](../docs/feasibility/FEASIBILITY.md) · [Weekly measurements](indicators.json).',
             '', '| Gate and deadline | Criterion | Current result |', '|---|---|---|']
    for group, deadline in [('G1', '2027-03-31'), ('G2', '2027-12-31')]:
        for key, passed in s['gates'][group].items():
            lines.append(f"| {group} · {deadline} | {GATE_LABELS[key]} | {'PASS' if passed else 'FAIL'} |")
    december = {}
    for entry in weeks:
        day = date.fromisoformat(entry['as_of'])
        if day.month == 12:
            december[day.year] = entry['projection']['year']
    late = [year for year, forecast in december.items() if type(forecast) is int and forecast > 2036]
    consecutive = sorted(y for y in late if y - 1 in late)
    trigger = (f"Public revision required for the December forecasts in {consecutive[-1]-1} and {consecutive[-1]}."
               if consecutive else 'No pair of consecutive December forecasts above 2036 has been recorded.')
    size = s.get('new_workload_basis', {})
    if size.get('basis') == 'KH1 proposed grouping':
        denominator = (f"On {size['date']} the KH1 partition of the five public proofs supplied "
                       f"{size['groups']:,} proposed New units, including {size['groups_1_to_9']:,} short units and "
                       f"{size['groups_helpers_only']:,} helper-only units. The 2026-12-01 planning assumption was 500. "
                       "[KH1 proposed grouping](../skeleton/proposed_grouping.json) · provenance: ai")
    else:
        denominator = 'The 2026-12-01 planning assumption was 500 New units.'
    lines.extend(['', '## Annual review', '', trigger, '',
                  'Each December uses the latest available December snapshot. An insufficient-data year does not qualify.',
                  '', '## Reading the measurements', '',
                  'A submitted weekly form contributes each timed step once. The latest form for the same judge, packet and '
                  'unchanged step replaces its earlier time. A correction retains the first logged date. '
                  'A new step edition or separately recorded reading can add hours. '
                  'A step-to-node correspondence alone earns no mathematical judgement. Anchor decisions and AI work earn no judged nodes. '
                  'The median requires ten distinct timed nodes. The first timed, accepted reading per node supplies its sample. '
                  'The 1.33 multiplier prices repeated independent readings separately.', '',
                  denominator, '',
                  'The latest four ISO weeks identify active judges. Regular status and specialties come from dated owner records. '
                  'The forecast retains the estimate of 300 Lib units, the measured Lib median, '
                  'the mean logged hours over eight ISO weeks including zero weeks, and 46 working weeks per year. '
                  'G2 adds 30% to the remaining hours. The initial 0 hours are a sum over empty evidence.', '',
                  'G1 counts the presence of the seven named nodes, readable G anchors and the RH.0 → RH.1 → RH.2 → A/B/C and C → T links. A statement-only node has no proof draft. G2 requires a complete, owner-scoped map of every '
                  'pinned Reduction source file to judged nodes. AI outlines alone cannot satisfy that criterion.',
                  '', '## Evidence inputs', '',
                  'The weekly recorder validates packet receipts. The skeleton records separate mathematical and anchor verdicts. '
                  'The human-only supplementary inputs live in [feasibility_inputs.json](feasibility_inputs.json). '
                  'Each profile, match or scope entry carries a date and the exact dated owner-transcription source. '
                  'A judge profile records judge, regular and specialties. A Lib match records unit, citation and receipt. '
                  'A scope entry maps each Reduction source file to its complete list of node IDs under files. '
                  'For reproducible edition sizes see [the source counts](../targets/README.md); the same counter applies to grh-compact/src.', ''])
    return '\n'.join(lines)


def size_paragraph(size, korean):
    groups = size['groups']
    targets = size['source_theorems']
    helpers = size['supplementary_declarations']
    standard, short, other = (size[k] for k in ('groups_10_to_20', 'groups_1_to_9', 'groups_helpers_only'))
    large = size['max_helpers_per_group']
    link = '../../skeleton/proposed_grouping.json'
    if korean:
        return (f"**{size['date']} KH1 실측.** 다섯 공개 정리에서 도달한 New 선언 중 원문에서 이름을 확인한 정리·보조정리 "
                f"{targets:,}개와 보조 선언 {helpers:,}개를 {groups:,}개 읽기 단위로 묶었다. 정리 10–20개를 "
                f"담은 단위는 {standard:,}개, 1–9개는 {short:,}개, 보조 선언만 담은 단위는 {other:,}개다. "
                f"한 단위의 보조 선언은 최대 {large:,}개다. 각 단위에는 공통 상위 정리에서 멤버까지의 실제 의존 간선이 있다. 2026-12-01의 중앙 가정은 "
                f"New 500단위였다. 이제 남은 작업량 공식에는 {groups:,}를 넣는다. 분할은 AI 제안이며 "
                f"단위별 난이도와 사람 시간은 미측정이다. [제안한 읽기 단위와 의존 간선]({link}) · provenance: ai")
    return (f"**KH1 measurement on {size['date']}.** The five public proofs reach {targets:,} source-named "
            f"New theorems and {helpers:,} additional New declarations. The proposed partition gives {groups:,} "
            f"reading units. Of these, {standard:,} contain 10–20 named theorems, {short:,} contain 1–9 "
            f"and {other:,} contain helpers alone. A unit can own up to {large:,} helpers. Each includes measured dependency paths from a common "
            "statement to its members. The 2026-12-01 planning baseline assumed 500 New units. The remaining "
            f"work formula now uses {groups:,}. The partition is an AI proposal. Its difficulty and human "
            f"reading times remain unmeasured. [Grouping and witnesses]({link}) · provenance: ai")


def update_series(previous, snapshot):
    weeks = list(previous)
    key = snapshot['week']
    if weeks:
        require(all(a['as_of'] < b['as_of'] and a['week'] < b['week'] for a, b in zip(weeks, weeks[1:])),
                'Weekly series is unordered or has duplicates')
        require(all(week_of(date.fromisoformat(row['as_of'])) == row['week'] for row in weeks),
                'Stored snapshot has inconsistent ISO week')
        require(snapshot['as_of'] >= weeks[-1]['as_of'], 'Refusing to backdate current source data')
        if weeks[-1]['week'] == key:
            weeks.pop()
    return weeks + [snapshot]


def run(root, as_of, check):
    from weekly_machine import folder_lock
    with folder_lock(root / 'progress'):
        return update_indicators(root, as_of, check)


def update_indicators(root, as_of, check):
    path = root / 'progress/indicators.json'
    previous = read_json(path)['weeks'] if path.exists() else []
    day = date.fromisoformat(as_of or (previous[-1]['as_of'] if previous else BASELINE))
    require(day >= date.fromisoformat(BASELINE), 'Date precedes the evidence baseline')
    inputs = read_json(root / 'progress/feasibility_inputs.json')
    metas = get_metas(root)
    events, aliases = weekly_events(root, metas, day.isoformat())
    nodes, judgments = skeleton_evidence(root, events, day, aliases)
    grouping = grouping_evidence(root, day.isoformat())
    snapshot = summarize(day, nodes, events, judgments, inputs, aliases, grouping)
    snapshot.update({'editions': measured_editions(root, inputs), 'machine': machine_evidence(root, metas, day.isoformat())})
    coverage = read_json(root / 'skeleton/evidence/reduction_coverage.json')
    require(coverage['target'] == snapshot['editions']['G']['commit'], 'Unexpected editorial coverage revision')
    snapshot['reduction_editorial_lines'] = dict(coverage['totals'])
    snapshot['compact_comparison_nodes'] = sum(1 for n in nodes.values() if n['anchors']['G-compact'] and not n['anchors']['G'])
    weeks = update_series(previous, snapshot)
    files = {path: json_text({'schema_version': 1, 'weeks': weeks}),
             root / 'progress/GATES.md': gates_markdown(weeks)}
    if grouping['basis'] == 'KH1 proposed grouping':
        for name, korean in [('FEASIBILITY.md', False), ('FEASIBILITY.ko.md', True)]:
            dest = root / 'docs/feasibility' / name
            before, begin, body = dest.read_text().partition('<!-- BEGIN KH1 measurement -->')
            _, end, after = body.partition('<!-- END KH1 measurement -->')
            require(begin and end, f'Missing KH1 measurement markers in {dest.name}')
            files[dest] = before + begin + '\n' + size_paragraph(grouping, korean) + '\n' + end + after
    for dest, content in files.items():
        if check:
            require(dest.exists() and dest.read_text() == content, f'Stale {dest.relative_to(root)}')
        elif not dest.exists() or dest.read_text() != content:
            write_atomic(dest, content.encode())
    return snapshot


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--as-of', help='Snapshot date (UTC); defaults to the last saved date.')
    parser.add_argument('--check', action='store_true', help='Compare files without writing')
    args = parser.parse_args()
    try:
        snap = run(ROOT, args.as_of, args.check)
        print(f"{snap['week']} through {snap['as_of']} · {snap['nodes']['judged']} judged · "
              f"{snap['human_hours']['cumulative']:g} logged human hours · {snap['projection']['year']}")
    except (OSError, KeyError, TypeError, ValueError) as error:
        parser.exit(1, f'Feasibility: {error}\n')


def skeleton_evidence(root, events, day, aliases):
    from skeleton_check import check_nodes, load_nodes
    nodes = load_nodes(root)
    check_nodes(root, nodes)
    return nodes, node_observations(nodes, events, day, aliases)


def node_observations(nodes, events, day, aliases=None):
    '''Translate already validated owner receipts into distinct dated readings.'''
    judgments = {}
    used_math_times = set()
    for node_id, node in nodes.items():
        decisions = []
        for field in ('math_verdicts', 'anchor_verdicts'):
            for row in node[field]:
                if row['date'] > day.isoformat():
                    continue
                key = row.get('weekly_receipt')
                if key is not None:
                    link = (aliases or {}).get(key)
                    key = link['key'] if link else key
                    require(key in events and (not link or link['attempted']),
                            f'{node_id}: the linked weekly time receipt is absent or withdrawn')
                    logged = link or events[key]
                    require(judge_name(row['judge']) == logged['judge'] and row['date'] == logged['date'] and
                            (row['time_minutes'] is None or row['time_minutes'] == logged['minutes']),
                            f'{node_id}: the linked weekly time belongs to a different reading')
                else:
                    key = '/'.join(['skeleton', node_id, field, fingerprint(row)])
                    event(events, key, row['judge'], row['date'], row['time_minutes'])
                if field == 'math_verdicts':
                    decisions.append((row, key))
        # A gap or deferral supersedes the previous mathematical decision.
        # The checker binds all retained judgements to the version actually read.
        decisions.sort(key=lambda pair: pair[0]['date'])
        if decisions and decisions[-1][0]['verdict'] == 'verified':
            last_open = max((i for i, (v, _) in enumerate(decisions) if v['verdict'] != 'verified'), default=-1)
            verified = [key for _, key in decisions[last_open + 1:]]
            key = next((k for k in verified if events[k]['minutes'] is not None), verified[0])
            require(key not in used_math_times, 'One timing receipt cannot measure two distinct nodes')
            used_math_times.add(key)
            judgments[node_id] = key
    return judgments


if __name__ == '__main__':
    main()
