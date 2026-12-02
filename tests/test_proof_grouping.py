"""Small measured-edge fixtures for the KH1 partition. These graphs are synthetic."""
from collections import defaultdict
from datetime import date
from pathlib import Path
import tempfile
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from feasibility import GROUPING_DATE, grouping_evidence, projection
from group_proof_dag import partition, summary_row


def vertex(idx, folder='New', theorem=True):
    return {'name': f'n{idx}', 'folder': folder, 'module': folder + '.Fixture', 'kind': 'theorem' if theorem else 'definition',
            'named_source_theorem': str(theorem).lower()}


class GroupTests(unittest.TestCase):
    def test_connected_units_and_separate_ownership(self):
        vertices = {0: vertex(0, 'ProjectRoot'), 1: vertex(1, 'ProjectRoot')}
        vertices.update((i, vertex(i, theorem=i % 3 != 0)) for i in range(2, 103))
        edges = defaultdict(set)
        for i in range(2, 103):
            edges[(i - 1) // 2].add(i)
        # A shared input and a structural cycle can occur without making the assignment ambiguous.
        edges[4].add(11)
        edges[12].add(6)
        groups = partition(vertices, edges, {6: ['RH.example']}, [0, 1])
        assigned = [v for group in groups for v in group['theorems'] + group['helpers']]
        self.assertCountEqual(assigned, range(2, 103))
        self.assertEqual(len(assigned), len(set(assigned)))
        self.assertGreater(summary_row(groups)['groups_10_to_20'], 0)
        self.assertTrue(any('RH.example' in g['skeleton_anchors'] for g in groups))
        for g in groups:
            self.assertLessEqual(len(g['theorems']), 20)
            self.assertTrue(all(vertices[v]['kind'] == 'theorem' for v in g['theorems']))
            reached = {g['parent_id']}
            for _ in g['witness_edges']:
                for u, v in g['witness_edges']:
                    self.assertIn(v, edges[u])
                    if u in reached:
                        reached.add(v)
            self.assertTrue(set(g['theorems'] + g['helpers']) <= reached)

    def test_residual_can_join_another_root_over_an_observed_shared_path(self):
        vertices = {0: vertex(0, 'ProjectRoot'), 1: vertex(1, 'ProjectRoot')}
        vertices.update((i, vertex(i)) for i in range(2, 19))
        edges = {0: {2}, 1: {2, 18}, 2: set(range(3, 18))}
        groups = partition(vertices, edges, {}, [0, 1])
        self.assertEqual(len(groups), 1)
        self.assertEqual(groups[0]['public_root'], 'n1')
        self.assertCountEqual(groups[0]['theorems'], range(2, 19))
        for u, v in groups[0]['witness_edges']:
            self.assertIn(v, edges[u])

    def test_helper_only_tree_and_unreachable_project_vertex(self):
        vertices = {0: vertex(0, 'ProjectRoot'), 1: vertex(1, theorem=False)}
        g = partition(vertices, {0: {1}}, {}, [0])
        self.assertEqual(summary_row(g)['groups_helpers_only'], 1)
        self.assertEqual(g[0]['helpers'], [1])
        vertices[2] = vertex(2)
        with self.assertRaisesRegex(ValueError, 'lack a project path'):
            partition(vertices, {0: {1}}, {}, [0])

    def test_dated_baseline_cannot_substitute_for_a_missing_measurement(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            self.assertEqual(grouping_evidence(root, '2026-12-01')['groups'], 500)
            with self.assertRaises(FileNotFoundError):
                grouping_evidence(root, GROUPING_DATE)

    def test_projection_uses_the_measured_count(self):
        args = (date(2030, 1, 1), 10, [60] * 10, 300, [], 480)
        self.assertEqual(projection(*args, new_total=25)['remaining_hours'], 19.95)
        self.assertGreater(projection(*args)['remaining_hours'], 19.95)
