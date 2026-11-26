"""Regression checks for published human-reading counts. Uses no verdict records."""
import unittest

from weekly_public import OWNER_NOTICE, check_programme, evidence_notice, programme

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

if __name__ == "__main__":
    unittest.main()
