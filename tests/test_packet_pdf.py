"""Regression checks for independently bound EN and KO judging packets."""
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import packet_pdf as packet


def sample_pdf(source):
    return (b"%PDF-1.4\n/Type /EmbeddedFile\n/Length " + str(len(source)).encode()
            + b"\n>>\nstream\n" + source + b"\nendstream\n%%EOF\n")


class PacketPDFTests(unittest.TestCase):
    def test_bilingual_checks_need_exact_source_with_no_render(self):
        with tempfile.TemporaryDirectory() as work:
            folder = Path(work)
            (folder / "reading_plan.json").write_text("{}")
            for lang in ("", ".ko"):
                source = ("English" if not lang else "한국어").encode()
                pdf = sample_pdf(source)
                (folder / f"PACKET{lang}.md").write_bytes(source)
                (folder / f"packet{lang}.pdf").write_bytes(pdf)
                (folder / f"packet{lang}.sha256").write_text(packet.manifest(source, pdf, lang))
            with patch.object(packet, "render_reading_pdf", side_effect=AssertionError):
                packet.process(folder, check=True)
                shortened = "한국".encode()
                (folder / "PACKET.ko.md").write_bytes(shortened)
                (folder / "packet.ko.sha256").write_text(packet.manifest(shortened, pdf, ".ko"))
                with self.assertRaisesRegex(ValueError, "exact PACKET.ko.md"):
                    packet.process(folder, check=True)

    def test_links_and_lean_indentation_survive_markdown_layout(self):
        source = [
            {"type": "block_html", "text": "<!-- step G-002-S1 -->"},
            {"type": "paragraph", "children": [{"type": "link", "link": "../../targets/G/MAP.md",
             "children": [{"type": "text", "text": "G map"}]}]},
            {"type": "block_code", "text": "theorem t : True := by\n  trivial\n"},
        ]
        renderer = packet.ReadingBlocks("2026-W50")
        with patch.object(renderer, "parse", return_value=source):
            rows = renderer.blocks("irrelevant")
        self.assertEqual([r[0] for r in rows], ["link", "code"])
        self.assertEqual(rows[0][1], "G map")
        self.assertTrue(rows[0][2].endswith("/blob/main/targets/G/MAP.md"))
        self.assertEqual(rows[1][1].replace("\u00a0", " "), "theorem t : True := by\n  trivial")
