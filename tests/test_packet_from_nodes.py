"""Small, fictitious packet editions exercise source evidence and owner-form protection."""
from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from packet_from_nodes import build
from weekly_records import PIN, digest, json_text


class SkeletonPacket(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.folder = self.root / "weekly/2026-W01"
        self.folder.mkdir(parents=True)
        header = "lemma sample : True"
        raw = header + " := by trivial\n"
        path = "grh/src/Lib/Sample.lean"
        row = dict(declaration="Sample.sample", line_start=2, line_end=2, end_column=len(header))
        anchor = dict(**row, path=path, statement_sha256=digest(header.encode()))
        node = dict(id="RH.1", status="drafted", title="Test input", title_ko="테스트",
                    statement_md="English statement.", statement_md_ko="간단 진술.",
                    proof_md="Suppose A.\n\nUse A.", proof_md_ko="짧은 개요.", anchors={"G": [anchor]})
        evidence = dict(pins={"G": PIN}, files={path: {"declarations": [dict(**row, statement=header)]}})
        self.plan = dict(week="2026-W01", unit="G-999", target_commit=PIN, skeleton_commit="1" * 40,
                         title_en="Test", title_ko="테스트", scope_en="Scope.", scope_ko="범위.",
                         inputs_en="Inputs.", inputs_ko="입력.", steps=[dict(
                             id="G-999-S1", node="RH.1", kind="assembly", anchors=["Sample.sample"],
                             question_en="Why?", question_ko="왜?", statement_ko="온전한 한국어 진술.",
                             proof_ko="온전한 한국어 풀이.", sources=[dict(
                                 declaration="Sample.sample", start=2, end=2, path=path,
                                 raw_lines=raw, sha256=digest(raw.encode()))])])
        store = {"skeleton/evidence/statements.json": evidence, "skeleton/nodes/RH.1.json": node}
        def frozen(root, revision, name):
            self.assertEqual(revision, "1" * 40)
            return store[name]
        lookup = patch("packet_from_nodes.skeleton_json", side_effect=frozen)
        lookup.start()
        self.addCleanup(lookup.stop)
        self.save_plan()

    def save_plan(self):
        (self.folder / "reading_plan.json").write_text(json_text(self.plan))

    def run_generator(self, check=False):
        with redirect_stdout(StringIO()):
            build(self.folder, self.root, "https://example.invalid/test", check=check)

    def test_offline_regeneration_translation_and_empty_rows(self):
        self.run_generator()
        self.run_generator(check=True)
        korean = (self.folder / "PACKET.ko.md").read_text()
        self.assertIn("온전한 한국어 풀이.", korean)
        self.assertIn("온전한 한국어 진술.", korean)
        self.assertIn("```lean\nlemma sample : True\n```", korean)
        self.assertIn("| G-999-S1 |  |  |  |", (self.folder / "VERDICTS.md").read_text())
        (self.folder / "PACKET.md").write_text("stale English")
        with self.assertRaisesRegex(ValueError, "rebuild"):
            self.run_generator(check=True)

    def test_tampering_with_raw_line_rejected_offline(self):
        self.plan["steps"][0]["sources"][0]["raw_lines"] += "changed proof"
        self.save_plan()
        with self.assertRaisesRegex(ValueError, "cached source lines"):
            self.run_generator()

    def test_owner_edits_survive_and_prevent_a_new_edition(self):
        self.run_generator()
        form = self.folder / "VERDICTS.md"
        form.write_text(form.read_text().replace("AI assistance used:", "AI assistance used: fictitious test"))
        self.run_generator(check=True)
        originals = {p: p.read_bytes() for p in self.folder.iterdir() if p.name != "reading_plan.json"}
        self.plan["steps"][0]["question_ko"] += " 질문 변경."
        self.save_plan()
        with self.assertRaisesRegex(ValueError, "Owner form has edits"):
            self.run_generator()
        self.assertEqual(originals, {p: p.read_bytes() for p in originals})
