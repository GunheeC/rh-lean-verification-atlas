"""The compact comparison fixes its denominator and shows pinned alternate signatures."""
import unittest

from blueprint import compact_signature, read
import compact_routes as routes


class CompactRoutesTests(unittest.TestCase):
    def test_offline_disposition_table_matches_all_historical_nodes_in_both_languages(self):
        text = (routes.ROOT / routes.DEST).read_text()
        self.assertEqual(routes.render(routes.ROOT), text)
        self.assertEqual(len(set(routes.BASELINE)), 25)
        for uid in routes.BASELINE:
            for suffix in ("", ".ko"):
                self.assertIn(f"[{uid}](../../site/blueprint/index{suffix}.html#{uid})", text)

    def test_proposed_compact_signature_checks_actual_excerpt_bytes(self):
        node_dir = routes.ROOT / "skeleton/nodes"
        parent = read(node_dir / "RH.1.3.json")
        branch = read(node_dir / f"{parent['alt_proofs'][0]}.json")
        anchor = branch["anchors"]["G-compact"][0]
        catalog = read(routes.ROOT / "skeleton/evidence/statements.json")
        self.assertTrue(compact_signature(catalog, anchor))
        with self.assertRaisesRegex(ValueError, "stale compact signature"):
            compact_signature(catalog, dict(anchor, statement_sha256="0" * 64))
