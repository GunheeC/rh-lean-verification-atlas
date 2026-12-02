"""Regression checks on the SCC map used for the public kernel-dependency DAG."""
import itertools
import unittest

from proof_dag import components, reach


class GraphTests(unittest.TestCase):
    def test_small_cyclic_graphs(self):
        # All directed graphs on three declarations include self-loops, disjoint
        # components, and a cycle with an edge to a component already finished.
        pairs = list(itertools.product(range(1, 4), repeat=2))
        for bits in range(1 << len(pairs)):
            adj = [[] for _ in range(4)]
            for i, (a, b) in enumerate(pairs):
                if bits & (1 << i):
                    adj[a].append((b << 3) | 1)
            comp, sizes = components(adj)
            expected = {v: reach(adj, [v]) for v in range(1, 4)}
            self.assertEqual(sum(sizes), 3)
            for a, b in pairs:
                self.assertEqual(comp[a] == comp[b], bool(expected[a][b] and expected[b][a]))
                if expected[a][b]:
                    self.assertGreaterEqual(comp[a], comp[b])
