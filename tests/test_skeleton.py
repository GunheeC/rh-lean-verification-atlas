"""Regression tests for statement identity, provenance and source coverage."""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import skeleton_check as sk


class SkeletonTests(unittest.TestCase):
    def test_public_schema_rejects_an_unknown_status(self):
        spec = sk.read_json(sk.ROOT / "skeleton/schema.json")
        node = sk.load_nodes()["RH.0"]
        node["status"] = "published"
        with self.assertRaisesRegex(ValueError, "expected one of"):
            sk.validate_schema(node, spec, spec["$defs"], node["id"])

    def test_blank_verdict_arrays_do_not_credit_judged_status(self):
        nodes = sk.load_nodes()
        node = nodes["RH.0"]
        node.update(status="judged", math_verdicts=[], anchor_verdicts=[])
        with self.assertRaisesRegex(ValueError, "incorrect node status"):
            sk.check_nodes(sk.ROOT, nodes)

    def test_missing_paragraph_provenance(self):
        nodes = sk.load_nodes()
        nodes["RH.0"]["provenance"].pop()
        with self.assertRaisesRegex(ValueError, "paragraph provenance"):
            sk.check_nodes(sk.ROOT, nodes)

    def test_control_character_in_formula_is_rejected(self):
        nodes = sk.load_nodes()
        nodes["RH.0"]["statement_md"] += "\x08eta"
        with self.assertRaisesRegex(ValueError, "control character"):
            sk.check_nodes(sk.ROOT, nodes)

    def test_open_boundary_requires_a_todo_and_cannot_claim_a_leaf(self):
        nodes = sk.load_nodes()
        node = next(n for n in nodes.values() if n.get("leaf"))
        node["status"] = "open"
        node["proof_md"] += " TODO: hand derivation."
        with self.assertRaisesRegex(ValueError, "open boundary"):
            sk.check_nodes(sk.ROOT, nodes)
        del node["leaf"]
        sk.check_nodes(sk.ROOT, nodes)
        for field in sk.MATH_FIELDS:
            if node.get(field):
                node[field] = node[field].replace("TODO", "Draft")
        with self.assertRaisesRegex(ValueError, "open boundary"):
            sk.check_nodes(sk.ROOT, nodes)

    def test_internal_span_binds_proof_bytes_independently_of_signature(self):
        nodes = sk.load_nodes()
        node = nodes["RH.1.1.3"]
        anchor = next(a for a in node["anchors"]["G"] if a.get("proof_span"))
        self.assertEqual((anchor["proof_span"]["line_start"], anchor["proof_span"]["line_end"]), (65, 91))
        anchor["proof_span"]["sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "proof span coverage or SHA-256"):
            sk.source_evidence(sk.ROOT, nodes)

    def test_alternate_proof_cycle(self):
        nodes = sk.load_nodes()
        nodes["RH.0"]["alt_proofs"].append("RH.0")
        with self.assertRaisesRegex(ValueError, "cycle"):
            sk.check_nodes(sk.ROOT, nodes)

    def test_dangling_children_and_alternate_proofs_report_the_source(self):
        for relation in ("children", "alt_proofs"):
            with self.subTest(relation=relation):
                nodes = sk.load_nodes()
                nodes["RH.2.14"][relation].append("RH.missing")
                with self.assertRaisesRegex(ValueError, rf"RH\.2\.14\.{relation}: dangling reference to RH\.missing"):
                    sk.check_nodes(sk.ROOT, nodes)

    def test_coverage_compares_actual_legacy_ids(self):
        original = sk.read_json
        for field in ("units", "weekly_steps"):
            def duplicate(path):
                data = original(path)
                if path.name == "legacy_map.json":
                    data[field][0] = data[field][1]
                return data
            with self.subTest(field=field), patch.object(sk, "read_json", side_effect=duplicate):
                with self.assertRaisesRegex(ValueError, "duplicate legacy"):
                    sk.check_legacy(sk.ROOT, sk.load_nodes())

    def test_new_week_must_be_mapped_to_its_planned_primary_node(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            packet = root / "weekly/2030-W03"
            packet.mkdir(parents=True)
            (root / "data").mkdir()
            (root / "skeleton").mkdir()
            (root / "data/unit_graph.json").write_text('{"edges":[]}')
            week, unit, sid = packet.name, "G-099", "G-099-S1"
            (packet / "meta.json").write_text(json.dumps(dict(
                week=week, units=[unit], target_commit="a" * 40, steps=[dict(id=sid)])))
            (packet / "reading_plan.json").write_text(json.dumps(dict(
                week=week, unit=unit, target_commit="a" * 40, steps=[dict(id=sid, node="RH.1")])))
            path = root / "skeleton/legacy_map.json"
            path.write_text('{"units": [], "weekly_steps": []}')
            nodes = {"RH.0": {}, "RH.1": {}}
            with self.assertRaisesRegex(ValueError, "Missing, extra, or duplicate legacy weekly step"):
                sk.check_legacy(root, nodes)
            row = dict(week=week, step=sid, nodes=["RH.0"], relation="reading-route", evidence="fixture")
            path.write_text(json.dumps(dict(units=[], weekly_steps=[row])))
            with self.assertRaisesRegex(ValueError, "wrong primary reading-plan node"):
                sk.check_legacy(root, nodes)
            row["nodes"] = ["RH.1"]
            path.write_text(json.dumps(dict(units=[], weekly_steps=[row])))
            sk.check_legacy(root, nodes)

    def test_edition_prefix_and_stale_cached_hash(self):
        nodes = sk.load_nodes()
        a = nodes["RH.0"]["anchors"]["G"][0]
        for node in nodes.values():
            for same in node["anchors"]["G"] or []:
                if (same["path"], same["line_start"]) == (a["path"], a["line_start"]):
                    same["statement_sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "statement SHA-256"):
            sk.source_evidence(sk.ROOT, nodes)
        a["path"] = "grh-compact/src/Main.lean"
        with self.assertRaisesRegex(ValueError, "source path"):
            sk.source_evidence(sk.ROOT, nodes)

    def test_multibyte_anchor_and_full_namespace(self):
        raw = "namespace N\nsection A\nlemma f :\n  π = π := rfl\nend A\nend N\n".encode()
        a = dict(declaration="N.f", line_start=3, line_end=4, end_column=len("  π = π".encode()))
        self.assertEqual(sk.extract(raw, a)["statement"], "lemma f :\n  π = π")
        with self.assertRaisesRegex(ValueError, "expected Q.f"):
            sk.extract(raw, {**a, "declaration": "Q.f"})
        with self.assertRaisesRegex(ValueError, "outside"):
            sk.extract(raw, {**a, "line_end": 8})
        with self.assertRaisesRegex(ValueError, "complete Lean"):
            sk.extract(raw, {**a, "end_column": 2})

    def test_attributes_and_delimiter_on_next_line(self):
        header = "@[simp] private lemma f : True"
        source = (header + "\n    := by trivial\n").encode()
        anchor = dict(declaration="f", line_start=1, line_end=1, end_column=len(header))
        self.assertEqual(sk.extract(source, anchor)["statement"], header)

    def test_edition_parent_and_terminal_boundary(self):
        nodes = sk.load_nodes()
        leaf = next(n for n in nodes.values() if n.get("leaf"))
        parent = leaf["parent"]
        leaf["parent"] = leaf["id"]
        with self.assertRaisesRegex(ValueError, "parent has no edge"):
            sk.check_nodes(sk.ROOT, nodes)
        leaf["parent"] = parent
        del leaf["leaf"]
        with self.assertRaisesRegex(ValueError, "terminal input"):
            sk.check_nodes(sk.ROOT, nodes)

    def test_mathlib_boundary_cannot_move_to_an_unpinned_revision(self):
        nodes = sk.load_nodes()
        leaf = next(n["leaf"] for n in nodes.values() if n.get("leaf", {}).get("kind") == "mathlib")
        leaf["url"] = "https://example.invalid/unpinned"
        with self.assertRaisesRegex(ValueError, "pinned leaf source"):
            sk.leaf_evidence(sk.ROOT, nodes)

    def test_range_cannot_extend_through_the_next_declaration(self):
        raw = b"lemma f : True := by trivial\nlemma g : True := by trivial\n"
        a = dict(declaration="f", line_start=1, line_end=2, end_column=len("lemma g : True"))
        with self.assertRaisesRegex(ValueError, "second declaration"):
            sk.extract(raw, a)

    def test_direct_root_checks_archive_bytes_against_git_blob(self):
        pins = sk.read_json(sk.ROOT / "targets/targets.json")["targets"]["O"]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / "src/Main.lean"
            path.parent.mkdir()
            path.write_text("example : True := True.intro\n")
            with self.assertRaisesRegex(ValueError, "Archive blob differs"):
                sk.read_blob(root, pins["commit"], "src/Main.lean", pins["archive_blobs"])

    def test_math_binding_independent_of_edition_anchor_binding_tracks_text_and_pin(self):
        node = sk.load_nodes()["RH.0"]
        targets = {"G": {"commit": "a" * 40}}
        old_math = sk.subject_hash(node, "math_verdicts")
        old_anchor = sk.subject_hash(node, "anchor_verdicts", targets, "G")
        node["edition_notes_md"] = "Revised edition correspondence comment."
        self.assertEqual(old_math, sk.subject_hash(node, "math_verdicts"))
        self.assertEqual(old_anchor, sk.subject_hash(node, "anchor_verdicts", targets, "G"))
        node["anchors"]["G"][0]["line_start"] += 1
        self.assertEqual(old_math, sk.subject_hash(node, "math_verdicts"))
        self.assertNotEqual(old_anchor, sk.subject_hash(node, "anchor_verdicts", targets, "G"))
        old_anchor = sk.subject_hash(node, "anchor_verdicts", targets, "G")
        node["statement_md_ko"] += "?"
        self.assertNotEqual(old_anchor, sk.subject_hash(node, "anchor_verdicts", targets, "G"))
        old_anchor = sk.subject_hash(node, "anchor_verdicts", targets, "G")
        targets["G"]["commit"] = "b" * 40
        self.assertNotEqual(old_anchor, sk.subject_hash(node, "anchor_verdicts", targets, "G"))

    def test_receipt_digest_cli_matches_library(self):
        import sys
        from io import StringIO
        command = ["skeleton_check.py", "--subject", "RH.0", "--scope", "math"]
        with patch.object(sys, "argv", command), patch("sys.stdout", new_callable=StringIO) as out:
            sk.main()
        self.assertEqual(out.getvalue().strip(), sk.subject_hash(sk.load_nodes()["RH.0"], "math_verdicts"))

    def test_owner_receipt_replay_binds_exact_new_bytes_and_current_subject(self):
        # Synthetic fixture in a disposable repository, using a dedicated test identity.
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            def git(*args):
                return subprocess.check_output(["git", "-C", str(root), *args], stderr=subprocess.PIPE).decode().strip()

            git("init", "--quiet")
            git("config", "user.name", "Fixture Reader")
            git("config", "user.email", "skeleton-test-fixture")
            git("config", "commit.gpgsign", "false")
            (root / "targets").mkdir()
            (root / "targets/targets.json").write_text('{"targets": {}}')
            git("add", "targets")
            git("commit", "--quiet", "-m", "fixture base")
            node = dict(id="RH.17", statement_md="Fixture.", children=[], alt_proofs=[])
            scope = "math_verdicts"
            form = dict(judge="Fixture Reader", date="2000-01-02", verdict="gap", time_minutes=1)
            entry = dict(form, node_id=node["id"], scope="math", content_sha256=sk.subject_hash(node, scope))
            path = root / "skeleton/owner-records/RH.17.json"
            path.parent.mkdir(parents=True)
            path.write_text(json.dumps([entry]))
            git("add", "skeleton")
            git("commit", "--quiet", "-m", "synthetic fixture receipt")
            verdict = dict(form, owner_commit=git("rev-parse", "HEAD"))
            with self.assertRaisesRegex(ValueError, "owner-authored"):
                sk.verify_verdict(root, node, scope, verdict)
            with patch.object(sk, "authorized", return_value=True):
                sk.verify_verdict(root, node, scope, verdict)
                for changed in (dict(verdict, time_minutes=True), dict(verdict, time_minutes=2)):
                    with self.assertRaisesRegex(ValueError, "matching receipt"):
                        sk.verify_verdict(root, node, scope, changed)
                with self.assertRaisesRegex(ValueError, "matching receipt"):
                    sk.verify_verdict(root, dict(node, statement_md="Revised."), scope, verdict)
                git("commit", "--allow-empty", "--quiet", "-m", "unrelated later fixture")
                with self.assertRaisesRegex(ValueError, "matching receipt"):
                    sk.verify_verdict(root, node, scope, dict(verdict, owner_commit=git("rev-parse", "HEAD")))


if __name__ == "__main__":
    unittest.main()
