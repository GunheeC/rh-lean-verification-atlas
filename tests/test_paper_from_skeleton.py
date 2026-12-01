"""Paper II includes the reduction and requires the exact current TeX in its PDF."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import paper_from_skeleton as paper


class PaperTests(unittest.TestCase):
    def test_reduction_graph_does_not_import_the_lower_map_into_the_paper(self):
        nodes = paper.ordered_nodes(paper.ROOT)
        expected = {p.stem for p in (paper.ROOT / "skeleton/nodes").glob("RH.1.*.json")}
        self.assertEqual({n["id"] for n in nodes}, expected | {"RH.0", "RH.1"})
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
            with patch.object(paper, "compile_pdf", side_effect=AssertionError("unexpected TeX build")):
                with self.assertRaisesRegex(ValueError, "summary.ko.md"):
                    paper.build(root, check=True)
            self.assertEqual(summary.read_text(), "stale")
