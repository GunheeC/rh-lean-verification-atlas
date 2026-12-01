"""Regression checks for published human-reading counts. Uses no verdict records."""
import unittest
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from weekly_public import OWNER_NOTICE, check_programme, evidence_notice, programme, week_index

class WeeklyPublicCounts(unittest.TestCase):
    def setUp(self):
        self.empty = dict(checked_steps=0, total_steps=12, covered_lines=0, checked_units=0, open_disputes=0)

    def test_bilingual_count_drift_is_rejected(self):
        for ko in (False, True):
            with self.subTest(korean=ko):
                canonical = programme(self.empty, ko)
                check_programme(canonical, canonical)
                changed = programme({**self.empty, "checked_steps": 3, "covered_lines": 8}, ko)
                with self.assertRaisesRegex(ValueError, "Stale"):
                    check_programme(changed, canonical)

    def test_duplicate_unattributed_gloss(self):
        for added in ("The maintainer has checked 4 steps.", "대상 G에서 소유자가 확인한 단계는 4개다."):
            canonical = programme(self.empty)
            with self.assertRaisesRegex(ValueError, "outside"):
                check_programme(canonical + "\n" + added, canonical)

    def test_owner_banner_applies_to_english_landing(self):
        self.assertEqual(evidence_notice("index.html", "historical"), OWNER_NOTICE)
        self.assertEqual(evidence_notice("README.md", "historical"), OWNER_NOTICE)
        self.assertIsNone(evidence_notice("weekly/2026-W49/PACKET.md", "historical"))

    def test_both_pdf_editions_and_topic_links_in_each_language(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "targets").mkdir()
            topics = {"G-013": ["G-002"]}
            (root / "targets/targets.json").write_text(json.dumps({"targets": {"G": {"packet_topic_units": topics}}}))
            metas = {"2026-W49": {"units": ["G-001"], "status": "draft"},
                     "2026-W50": {"units": ["G-013"], "status": "draft"}}
            for week in metas:
                folder = root / "weekly" / week
                folder.mkdir(parents=True)
                (folder / "PACKET.md").write_text("# " + week + " · Criterion\n")
                (folder / "PACKET.ko.md").write_text("# " + week + " · 판정법\n")
            (root / "weekly/2026-W50/packet.ko.pdf").touch()
            for ko in (False, True):
                table = week_index(root, metas, ko)
                self.assertIn(f"2026-W50/PACKET{'.ko' if ko else ''}.md", table)
                self.assertIn("2026-W50/packet.ko.pdf", table)
                self.assertIn("2026-W50/packet.pdf", table)
                self.assertNotIn("2026-W49/packet.ko.pdf", table)
                self.assertIn("G-013 → [G-002](../targets/G/MAP.md#g-002)", table)

if __name__ == "__main__":
    unittest.main()
