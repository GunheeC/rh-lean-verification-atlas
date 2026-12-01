"""A comparative reading stays tied to the source edition of its actual proof."""
from copy import deepcopy
import unittest

import skeleton_check as sk


class CompactLeaves(unittest.TestCase):
    def test_bypass_must_reach_an_anchored_compact_node(self):
        nodes = sk.load_nodes()
        base = nodes['RH.1.4.5']
        base['compact_route_relation'] = 'bypass'
        base['alt_proofs'] = ['RH.3.7']
        nodes['RH.3.7']['anchors']['G-compact'] = None
        with self.assertRaisesRegex(ValueError, 'compact'):
            sk.check_nodes(sk.ROOT, nodes)

    def test_project_leaf_cannot_borrow_another_compact_header(self):
        nodes = sk.load_nodes()
        route = deepcopy(nodes['RH.3.7'])
        route['leaf']['url'] = route['leaf']['url'].split('#')[0] + '#L1'
        with self.assertRaisesRegex(ValueError, 'G-compact declaration permalink'):
            sk.leaf_evidence(sk.ROOT, {route['id']: route})
