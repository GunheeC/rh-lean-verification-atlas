"""Paper II includes the reduction and requires the exact current TeX in its PDF."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import paper_from_skeleton as paper


class PaperTests(unittest.TestCase):
    def test_reduction_includes_data_and_lattices_and_stops_at_the_three_inputs(self):
        nodes = paper.ordered_nodes(paper.ROOT)
        ids = {n["id"] for n in nodes}
        self.assertTrue({"RH.0", "RH.1", "RH.2", "RH.2.D", "RH.2.T", *paper.BOUNDARY} <= ids)
        self.assertFalse(any(uid.startswith(b + ".") for uid in ids for b in paper.BOUNDARY))
        self.assertTrue(any(n["id"].startswith("RH.2.D.") and n.get("proof_md") for n in nodes))
        self.assertTrue(any(n["id"].startswith("RH.2.T.") and n.get("proof_md") for n in nodes))
        contents = paper.manuscript(paper.ROOT, nodes, paper.korean_sections(nodes))
        self.assertEqual(contents.count(r"\section*{Statement "), len(nodes))
        self.assertEqual(contents.count(r"\section*{한국어 요약 "), 2)

    def test_pdf_check_rejects_different_attached_source_or_changed_pdf_bytes(self):
        directory = paper.ROOT / paper.PAPER
        pdf = (directory / "paper_II.pdf").read_bytes()
        tex = (directory / "paper_II.tex").read_bytes()
        receipt = (directory / "paper_II.sha256").read_text()
        self.assertEqual(paper.pdf_info(pdf, tex), receipt)
        with self.assertRaisesRegex(ValueError, "exact generated TeX"):
            paper.pdf_info(pdf, tex + b"% changed source")
        self.assertNotEqual(paper.pdf_info(pdf + b"\n", tex), receipt)

    def test_check_does_not_compile_or_repair_a_changed_summary(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            for name in ("skeleton", "sources", "targets"):
                (root / name).symlink_to(paper.ROOT / name, target_is_directory=True)
            destination = root / paper.PAPER
            destination.mkdir(parents=True)
            for p in (paper.ROOT / paper.PAPER).glob("paper_II.*"):
                (destination / p.name).symlink_to(p)
            summary = destination / "summary.ko.md"
            summary.write_text("stale")
            with patch.object(paper, "render_reading_pdf", side_effect=AssertionError("unexpected PDF rebuild")):
                with self.assertRaisesRegex(ValueError, "summary.ko.md"):
                    paper.build(root, check=True)
            self.assertEqual(summary.read_text(), "stale")
