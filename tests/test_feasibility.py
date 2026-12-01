"""Synthetic examples. No fixture represents an actual participant or verdict."""
from datetime import date
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))

import feasibility as f

FIXTURE = Path(__file__).with_name('fixtures') / 'feasibility.json'


class ForecastTests(unittest.TestCase):
    def test_median_eight_weeks_46_weeks_and_margin(self):
        x = f.read_json(FIXTURE)
        got = f.projection(date.fromisoformat(x['date']), x['judged'], x['node_minutes'],
                           x['matched'], x['lib_minutes'], x['eight_week_minutes'])
        for key, wanted in [('weekly_hours_last_8_weeks', 'expected_weekly_hours'),
                            ('remaining_hours', 'expected_remaining_hours'), ('year', 'expected_year'),
                            ('year_with_30_percent_margin', 'expected_year_with_margin')]:
            self.assertEqual(got[key], x[wanted])

    def test_below_threshold_missing_lib_or_zero_throughput(self):
        for counts, matched, costs, recent in [(9, 1, [30], 600), (10, 1, [], 600), (10, 300, [], 0)]:
            x = f.projection(date(2030, 1, 1), 15, [120] * counts, matched, costs, recent)
            self.assertEqual(x['year'], f.INSUFFICIENT)
            self.assertEqual(x['year_with_30_percent_margin'], f.INSUFFICIENT)
        self.assertIsInstance(f.projection(date(2030, 1, 1), 15, [120] * 10, 300, [], 600)['year'], int)

    def test_published_weeks_are_preserved_and_same_week_is_idempotent(self):
        first = {'week': '2026-W53', 'as_of': '2026-12-31'}
        second = {'week': '2027-W01', 'as_of': '2027-01-04'}
        series = f.update_series([first], second)
        self.assertEqual(series, [first, second])
        self.assertEqual(series, f.update_series(series, second))
        with self.assertRaisesRegex(ValueError, 'backdate'):
            f.update_series(series, first)


def owner_fields(day):
    return {'date': day, 'source': f"transcribed from the owner's message of {day}"}


class SnapshotTests(unittest.TestCase):
    def setUp(self):
        self.day = date(2030, 1, 7)  # Monday
        self.today = self.day.isoformat()
        self.events = {}
        self.nodes = {i: {'statement_md': 'fixture', 'anchors': {'G': [1]}, 'children': c, 'proof_md': None}
                      for i, c in f.TOP_LINKS.items()}
        self.inputs = {'reduction_files': ['a.lean', 'b.lean'], 'reduction_scope': None,
                       'lib_matches': [], 'judge_profiles': []}

    def take(self, judgments=None):
        return f.summarize(self.day, self.nodes, self.events, judgments or {}, self.inputs)

    def test_open_boundary_with_explanatory_prose_is_counted_separately(self):
        self.nodes['RH.1'].update(status='open', proof_md='Description of the outstanding obligation.')
        counts = self.take()['nodes']
        self.assertEqual((counts['drafted'], counts['open'], counts['judged']), (0, 1, 0))
        self.assertEqual(counts['total'], counts['statement_only'] + counts['open'])

    def test_calendar_boundaries_null_and_source(self):
        for key, day, mins in [('old', '2029-11-18', 60), ('eight', '2029-11-19', 120),
                               ('four', '2029-12-17', 30), ('earlier', '2029-12-16', 20),
                               ('this', self.today, 90), ('future', '2030-01-08', 1000),
                               ('untimed', self.today, None)]:
            f.event(self.events, key, key, day, mins)
        s = self.take()
        self.assertEqual(s['human_hours']['week'], 1.5)
        self.assertAlmostEqual(s['human_hours']['cumulative'], 320 / 60, places=6)
        self.assertEqual(s['active_judges_last_4_weeks']['judges'], ['four', 'this', 'untimed'])
        self.assertAlmostEqual(s['projection']['weekly_hours_last_8_weeks'], (120+30+20+90) / 480, places=6)
        self.assertIsNone(s['median_hours_per_judged_node'])
        self.assertTrue(s['gates']['G1']['top_three_layers'])
        self.assertFalse(s['gates']['G2']['all_reduction_judged'])

    def test_ten_distinct_timed_readings_and_owners_filters(self):
        judgments = {}
        for i in range(10):
            key = f'work{i}'
            node = f'N{i}'
            judge = ['fixture A', 'fixture B', 'fixture C'][i % 3]
            self.nodes[node] = {'proof_md': 'fixture'}
            f.event(self.events, key, judge, self.today, 60 if i < 5 else 120)
            judgments[node] = key
        f.event(self.events, 'literature', f.OWNER['name'], self.today, 45)
        self.inputs['lib_matches'] = [dict(unit='fixture', citation='fixture page 42',
                                           receipt='literature', **owner_fields(self.today))]
        self.inputs['judge_profiles'] = [dict(judge=j, specialties=(['Galois representations'] if j.endswith('A') else []),
                                              regular=True, **owner_fields(self.today))
                                          for j in ['fixture A', 'fixture B', 'fixture C', f.OWNER['name']]]
        self.inputs['reduction_scope'] = dict(files={'a.lean': ['N0'], 'b.lean': ['N9']}, **owner_fields(self.today))
        s = self.take(judgments)
        self.assertEqual(s['median_hours_per_judged_node'], 1.5)
        self.assertTrue(s['gates']['G2']['one_relevant_specialist'])
        self.assertEqual(len(s['active_judges_last_4_weeks']['regular_nonowners']), 3)
        self.assertTrue(s['gates']['G2']['all_reduction_judged'])
        self.assertEqual(s['lib']['median_hours'], .75)
        self.assertEqual(s['lib']['matched'], 1)
        with self.assertRaisesRegex(ValueError, 'once'):
            self.inputs['lib_matches'][0]['receipt'] = judgments['N0']
            self.take(judgments)

    def test_machine_tracks_an_unrun_week_without_a_timestamp(self):
        from weekly_machine import new_machine
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            packet = root / 'weekly' / '2026-W49'
            packet.mkdir(parents=True)
            (packet / 'machine.json').touch()
            meta = {'week': packet.name, 'edition_sha256': 'fixture'}
            rec = new_machine(meta)
            with patch('weekly_machine.machine_record', return_value=rec):
                s = f.machine_evidence(root, {packet.name: meta}, self.today)[packet.name]
            self.assertEqual([s[k] for k in ('m0', 'm1', 'm2')], ['not-run'] * 3)
            self.assertNotIn('m0_date', s)
            self.assertNotIn('k1', s)
            self.assertNotIn('k2', s)

    def test_owner_time_reuse_math_vs_anchor_and_as_of_verdict(self):
        stamp = self.today
        judge = 'fixture reader'
        shared = 'fixture-form/fixture-step'
        f.event(self.events, shared, judge, stamp, 75)
        a = dict(weekly_receipt=shared, judge=judge, date=stamp, verdict='verified',
                 time_minutes=75, owner_commit='fixture')
        n = {'proof_md': 'synthetic', 'math_verdicts': [], 'anchor_verdicts': [dict(a, edition='G')]}
        nodes = {'N0': n}
        self.assertEqual(f.node_observations(nodes, self.events, self.day), {})
        n['math_verdicts'] = [a, dict(a, verdict='gap', date='2030-01-08', weekly_receipt=None, time_minutes=10)]
        self.assertEqual(f.node_observations(nodes, self.events, self.day), {'N0': shared})
        self.assertEqual(len(self.events), 1)
        self.assertEqual(f.node_observations(nodes, self.events, date(2030, 1, 8)), {})
        self.assertEqual(sum(e['minutes'] for e in self.events.values()), 85)
        n['math_verdicts'] = [dict(a, time_minutes=76)]
        with self.assertRaisesRegex(ValueError, 'different reading'):
            f.node_observations(nodes, self.events, self.day)

    def test_korean_only_proof_and_later_first_timed_verified_reading(self):
        self.nodes['RH.0']['proof_md_ko'] = '가상 초안'
        self.assertEqual(self.take()['nodes']['drafted'], 1)
        first = dict(judge='fixture', date='2030-01-06', verdict='verified', time_minutes=None, owner_commit='fixture')
        second = dict(first, date=self.today, time_minutes=75)
        n = {'proof_md_ko': '가상 초안', 'math_verdicts': [first, second], 'anchor_verdicts': []}
        decisions = f.node_observations({'N0': n}, self.events, self.day)
        self.assertEqual(self.events[decisions['N0']]['minutes'], 75)

    def test_single_timing_cannot_measure_multiple_nodes(self):
        shared = 'same owner form and step'
        f.event(self.events, shared, 'fixture', self.today, 60)
        a = dict(weekly_receipt=shared, judge='fixture', date=self.today, verdict='verified',
                 time_minutes=60, owner_commit='fixture')
        n = {'proof_md': 'fixture', 'math_verdicts': [a], 'anchor_verdicts': []}
        with self.assertRaisesRegex(ValueError, 'two distinct nodes'):
            f.node_observations({'N0': n, 'N1': n}, self.events, self.day)

    def test_yearly_review_uses_two_consecutive_measured_decembers(self):
        s = self.take()
        def dec(year, forecast):
            return dict(s, as_of=f'{year}-12-20', projection=dict(s['projection'], year=forecast))
        self.assertIn('revision required', f.gates_markdown([dec(2029, 2037), dec(2030, 2038)]))
        for earlier in (dec(2029, f.INSUFFICIENT), dec(2028, 2038)):
            self.assertNotIn('revision required', f.gates_markdown([earlier, dec(2030, 2038)]))

    def test_form_correction_replaces_step_time_and_preserves_unchanged_rows(self):
        def form(sha, day, cost, other_hash='s2'):
            return ('record', {'form_sha256': sha, 'week': '2030-W01', 'date': day,
                               'reader': {'name': 'fixture judge'}, 'step_sha256': {'S1': 's1', 'S2': other_hash},
                               'rows': {'S1': {'time_minutes': cost, 'verdict': 'checked-correct'},
                                        'S2': {'time_minutes': 40, 'verdict': 'checked-correct'}}})
        first = form('original', '2030-01-04', 10)
        revised = form('amended', '2030-01-07', 15)
        records = [first, revised, form('new-text', '2030-01-08', 15, 's2-revised')]
        rows, aliases = f.form_readings(records, '2030-01-06')
        self.assertEqual(sum(r['minutes'] for r in rows.values()), 50)
        self.assertNotIn('amended/S1', aliases)
        rows, aliases = f.form_readings(records, '2030-01-07')
        self.assertEqual(sum(r['minutes'] for r in rows.values()), 55)
        self.assertEqual(rows['original/S2']['date'], '2030-01-04')
        self.assertEqual(aliases['amended/S1']['key'], 'original/S1')
        a = dict(weekly_receipt='amended/S1', judge='fixture judge', date='2030-01-07',
                 verdict='verified', time_minutes=15, owner_commit='fixture')
        n = {'math_verdicts': [a], 'anchor_verdicts': []}
        self.assertEqual(f.node_observations({'N0': n}, rows, self.day, aliases), {'N0': 'original/S1'})
        self.assertEqual(len(rows), 2)
        rows, _ = f.form_readings(records, '2030-01-08')
        self.assertEqual(sum(r['minutes'] for r in rows.values()), 95)

    def test_changed_reduction_denominator_is_rejected(self):
        x = f.read_json(f.ROOT / 'progress/feasibility_inputs.json')
        x['reduction_files'].pop()
        with self.assertRaisesRegex(ValueError, 'pinned source'):
            f.measured_editions(f.ROOT, x)

    def test_refuses_conflicting_same_work(self):
        f.event(self.events, 'work', 'fixture', self.today, 15)
        f.event(self.events, 'work', 'fixture', self.today, 15)
        with self.assertRaisesRegex(ValueError, 'Conflicting'):
            f.event(self.events, 'work', 'fixture', self.today, 30)
        with self.assertRaises(ValueError):
            f.event(self.events, 'other', 'fixture', self.today, True)


if __name__ == '__main__':
    unittest.main()
