"""Use isolated fictitious packets to exercise recording and current-edition counters."""
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from record_verdicts import record
from signoff_records import load_records as legacy_records
from weekly_records import (LEGACY_HEADER, PIN, TIMED_HEADER, blank_form, counters, current_meta,
                            digest, evidence, finalize_packet, json_text, parse_form, read_json,
                            record_body, step_states, validate)


class PacketTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.week = "2000-W01"
        self.folder = self.root / "weekly" / self.week
        self.directory = self.root / "signoffs/records"
        self.directory.mkdir(parents=True)
        self.folder.mkdir(parents=True)
        (self.root / "targets").mkdir()
        (self.root / "targets/targets.json").write_text(json_text({"current_target": "G", "targets": {"G": {"commit": PIN}}}))
        self.form = self.folder / "VERDICTS.md"
        self.sid = "G-001-S1"
        self.other = "G-002-S1"
        self.meta = dict(week=self.week, target="G", target_commit=PIN, estimated_hours=3,
                         units=["G-001", "G-002"], status="released",
                         steps=[dict(id=sid, kind="assembly",
                                     ranges=[dict(source="G", path="grh/src/Example.lean", start=i, end=i+2,
                                                  sha256="a"*64)]) for i, sid in enumerate([self.sid, self.other], 1)])
        self.packet = "\n".join(f"<!-- step {sid} -->\nTEST-ONLY: fictitious text.\n<!-- /step -->"
                                for sid in [self.sid, self.other])
        for lang in ("PACKET.md", "PACKET.ko.md"):
            (self.folder / lang).write_text(self.packet)
        self.meta = finalize_packet(self.folder, self.meta)
        # These packets and signatures are fictitious. Machine evidence has its own tests.
        release_guard = patch("weekly_machine.machine_record")
        self.machine_receipt = release_guard.start()
        self.addCleanup(release_guard.stop)
        self.install_machine()

    def install_machine(self):
        synthetic = {"target_commit": PIN, "edition_sha256": self.meta["edition_sha256"], "machine": "passed",
                     "m0": {"status": "passed"}, "m1": {"status": "passed", "date": "2000-01-02"}}
        self.machine_receipt.return_value = synthetic
        (self.folder / "machine.json").write_text(json_text(synthetic))

    def fill(self, values=("checked-correct", "checked-correct"), source=True):
        text = blank_form(self.meta).replace("total time spent:", "total time spent: fixture one hour")
        text = text.replace("AI assistance used:", "AI assistance used: none")
        text = text.replace("\nattestation:\n", "\nattestation: Fictitious test attestation.\n")
        if source:
            text = text.replace("source:", "source: transcribed from the owner's message of 2000-01-04")
        for sid, v, minutes in zip([self.sid, self.other], values, [15, 45]):
            text = text.replace(f"| {sid} |  |  |  |", f"| {sid} | {v} | {minutes} | α,  β:  test-only. |")
        self.form.write_text(text)

    def intake(self):
        return record(self.root, self.week)

    def test_blank_partial_and_missing_provenance(self):
        with self.assertRaisesRegex(ValueError, "blank verdict"):
            self.intake()
        self.fill(("", "not-attempted"))
        with self.assertRaisesRegex(ValueError, "blank verdict"):
            self.intake()
        self.fill(source=False)
        with self.assertRaisesRegex(ValueError, "provenance"):
            self.intake()
        self.assertEqual(list(self.directory.iterdir()), [])
        self.assertEqual(counters(self.root)["checked_steps"], 0)

    def test_superseded_metadata_form_and_stored_step(self):
        self.fill()
        raw = self.form.read_text()
        self.form.write_text(raw.replace(self.meta["edition_sha256"], "e"*64))
        with self.assertRaisesRegex(ValueError, "superseded"):
            self.intake()
        self.form.write_text(raw)
        names = self.intake()
        r = read_json(self.directory / names[0])
        r["step_sha256"][self.sid] = "b"*64
        (self.directory / names[0]).write_text(json_text(r))
        self.assertTrue(validate(self.root))
        with self.assertRaises(ValueError):
            counters(self.root)
        (self.folder / "PACKET.ko.md").write_text(self.packet + "\nchanged")
        with self.assertRaisesRegex(ValueError, "superseded"):
            current_meta(self.folder)

    def test_drafts_cannot_carry_reader_entries(self):
        self.meta = finalize_packet(self.folder, dict(self.meta, status="draft"))
        self.assertEqual(validate(self.root), [])
        raw = self.form.read_text()
        for old, new in (("attestation:\n", "attestation: fixture\n"),
                         (f"| {self.sid} |  |  |  |", f"| {self.sid} |  | 0 |  |")):
            self.form.write_text(raw.replace(old, new))
            self.assertIn("must be blank", validate(self.root)[0])
            with self.assertRaisesRegex(ValueError, "released"):
                self.intake()

    def test_release_guard_precedes_intake_of_filled_form(self):
        self.fill()
        self.machine_receipt.side_effect = ValueError("fixture M1 pending")
        with self.assertRaisesRegex(ValueError, "M1 pending"):
            self.intake()
        self.machine_receipt.assert_called_once_with(self.folder.resolve(), self.meta)
        self.assertFalse(list(self.directory.glob("*.yaml")))
        self.assertFalse((self.folder / "evidence").exists())

    def test_chat_message_must_follow_m1_for_this_edition(self):
        self.fill()
        self.form.write_text(self.form.read_text().replace("2000-01-04", "2000-01-01"))
        with self.assertRaisesRegex(ValueError, "predates"):
            self.intake()
        self.assertFalse(list(self.directory.glob("*.yaml")))

    def test_minutes_must_be_entered_and_preserved(self):
        self.fill()
        original = self.form.read_text()
        for value in ("", "-1", "1.5", "1h", "true"):
            self.form.write_text(original.replace(" | 15 |", f" | {value} |"))
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, "time_minutes"):
                self.intake()
        self.form.write_text(original.replace(" | 15 |", " | 0 |"))
        name, _ = self.intake()
        stored = read_json(self.directory / name)
        self.assertEqual(stored["rows"][self.sid]["time_minutes"], 0)
        self.assertIn("| checked-correct | 0 |", (self.folder / "REPORT.md").read_text())
        stored["rows"][self.sid]["time_minutes"] = False
        (self.directory / name).write_text(json_text(stored))
        self.assertTrue(validate(self.root))

    def test_old_receipts_replay_without_invented_minutes(self):
        self.fill()
        legacy = self.form.read_text().replace(TIMED_HEADER, LEGACY_HEADER).replace(
            "|---|---|---|---|", "|---|---|---|").replace(" | 15 |", " |").replace(" | 45 |", " |")
        self.form.write_text(legacy)
        with self.assertRaisesRegex(ValueError, "time_minutes"):
            self.intake()
        raw = legacy.encode()
        fields, _ = parse_form(raw, self.meta, True, allow_legacy=True)
        proof = dict(kind="chat", source=fields["source"], date="2000-01-04")
        path = evidence(self.folder, digest(raw), ".md")
        path.parent.mkdir()
        path.write_bytes(raw)
        evidence(self.folder, self.meta["edition_sha256"], ".json").write_text(json_text(self.meta))
        for unit in self.meta["units"]:
            body = record_body(self.meta, unit, raw, proof, allow_legacy=True)
            name = f"2000-01-04_{unit}_gunhee-cho_1.yaml"
            (self.directory / name).write_text(json_text(body))
            self.assertTrue(all("time_minutes" not in row for row in body["rows"].values()))
        (self.folder / "meta.json").write_text(json_text(dict(self.meta, status="recorded")))
        archived = {p: p.read_bytes() for p in self.directory.iterdir()}
        self.assertEqual(len(self.intake()), len(archived))
        self.assertEqual(archived, {p: p.read_bytes() for p in self.directory.iterdir()})
        self.assertIn("| checked-correct | — |", (self.folder / "REPORT.md").read_text())
        self.assertEqual(validate(self.root), [])

    def test_union_one_reader_and_idempotent_retry(self):
        self.fill()
        names = self.intake()
        self.assertEqual(self.intake(), names)
        self.assertEqual(len(list(self.directory.iterdir())), 2)
        self.assertEqual(legacy_records(self.root), [])
        self.assertEqual(validate(self.root), [])
        self.assertEqual(counters(self.root), {"checked_steps": 2, "total_steps": 2, "covered_lines": 4,
                                               "checked_units": 2, "open_disputes": 0})
        self.assertEqual(read_json(self.directory/names[0])["rows"][self.sid]["notes"], "α,  β:  test-only.")
        self.assertIn("α, β:", (self.folder / "REPORT.ko.md").read_text())
        self.assertIn("| Human-checked steps | 0 | 2 |", (self.folder / "REPORT.md").read_text())
        for f in ("REPORT.md", "REPORT.ko.md"):
            self.assertTrue((self.folder / f).is_file())

    def test_resume_after_partial_install(self):
        self.fill()
        from record_verdicts import preserve
        def interrupted(path, data):
            if path.name.endswith("G-002_gunhee-cho_1.yaml"):
                raise OSError("simulated interruption")
            return preserve(path, data)
        with patch("record_verdicts.preserve", interrupted), self.assertRaisesRegex(OSError, "interruption"):
            self.intake()
        self.assertEqual(counters(self.root)["checked_steps"], 0)
        self.assertTrue(validate(self.root))
        first = {p.name: p.read_bytes() for p in self.directory.iterdir()}
        names = self.intake()
        self.assertEqual(len(first), 1)
        self.assertEqual({name: (self.directory/name).read_bytes() for name in first}, first)
        self.assertEqual(len(names), 2)
        self.assertEqual(validate(self.root), [])

    def test_dispute_cannot_be_overwritten_or_double_counted(self):
        self.fill(("error-found", "correct-with-reservation"))
        a, _ = self.intake()
        self.fill()
        self.intake()
        self.assertEqual(step_states(self.root)[self.sid], "disputed")
        self.assertEqual(counters(self.root)["checked_steps"], 1)
        entries = list((self.root / "questions/weekly").glob("*.md"))
        self.assertEqual(len(entries), 1)
        self.assertIn("disputed", entries[0].read_text())
        folder = self.root / "questions/weekly-resolutions"
        folder.mkdir()
        res = dict(record=a, step=self.sid, step_sha256=self.meta["steps"][0]["sha256"], reader="Gunhee Cho",
                   date="2000-01-05", attestation="TEST ONLY", explanation="TEST ONLY", source="TEST ONLY",
                   verdict="checked-correct")
        p = folder / "test-only.json"
        p.write_text(json_text(res))
        self.assertTrue(validate(self.root))
        res["reader"] = "Fictitious second reader"
        res["source"] = "transcribed from Fictitious second reader's message of 2000-01-05"
        p.write_text(json_text(res))
        self.intake()
        self.assertEqual(counters(self.root)["open_disputes"], 0)
        self.assertEqual(validate(self.root), [])

    def test_a_new_edition_supersedes_only_changed_step_text(self):
        self.fill(("gap-found", "error-found"))
        self.intake()
        self.form.write_text(blank_form(self.meta))
        p = self.folder / "PACKET.ko.md"
        p.write_text(p.read_text().replace("fictitious text.", "revised fictitious text.", 1))
        self.meta = finalize_packet(self.folder, dict(self.meta, status="released"))
        self.install_machine()
        self.assertEqual(step_states(self.root), {self.sid: "awaiting human check", self.other: "disputed"})
        self.fill()
        self.intake()
        self.assertEqual(counters(self.root)["open_disputes"], 1)
        self.assertEqual(validate(self.root), [])

    def test_github_route_authorship_parent_change_and_unmodified_rows(self):
        # All commits are synthetic and local to the temporary directory.
        def g(*args):
            return subprocess.run(["git", "-C", str(self.root), *args], check=True,
                                  capture_output=True).stdout.decode().strip()
        def identity(name, email):
            g("config", "user.name", name)
            g("config", "user.email", email)
        g("init")
        identity("Fictitious other", "fake" + "@example.invalid")
        g("add", "weekly")
        g("commit", "-m", "blank fixture")
        self.fill(source=False)
        g("add", "weekly")
        g("commit", "-m", "other author fixture")
        with self.assertRaisesRegex(ValueError, "identity"):
            record(self.root, self.week, g("rev-parse", "HEAD"))
        identity("Gunhee Cho", "GunheeC@users.noreply.github.com")
        g("commit", "--allow-empty", "-m", "unrelated owner metadata fixture")
        with self.assertRaisesRegex(ValueError, "did not edit"):
            record(self.root, self.week, g("rev-parse", "HEAD"))
        self.form.write_text(self.form.read_text().replace("fixture one hour", "fixture two hours"))
        g("add", "weekly")
        g("commit", "-m", "only time field changed")
        with self.assertRaisesRegex(ValueError, "another author"):
            record(self.root, self.week, g("rev-parse", "HEAD"))
        self.form.write_text(self.form.read_text().replace("α,  β:  test-only.", "owner fixture note")
                             .replace("Fictitious test attestation.", "Owner test fixture attestation.")
                             .replace("AI assistance used: none", "AI assistance used: none (fixture)"))
        (self.folder / "meta.json").write_text(json_text(dict(self.meta, status="draft")))
        g("add", "weekly")
        g("commit", "-m", "owner form on unreleased fixture edition")
        too_early = g("rev-parse", "HEAD")
        (self.folder / "meta.json").write_text(json_text(self.meta))
        with self.assertRaisesRegex(ValueError, "precedes packet release"):
            record(self.root, self.week, too_early)
        self.form.write_text(self.form.read_text().replace("owner fixture note", "owner final fixture note"))
        g("add", "weekly")
        g("commit", "-m", "owner final fixture")
        submission = g("rev-parse", "HEAD")
        names = record(self.root, self.week, submission)
        self.assertEqual(len(names), 2)
        g("add", ".")
        g("commit", "-m", "test-only recorded receipt")
        unrelated = g("rev-parse", "HEAD")
        with tempfile.TemporaryDirectory() as temp:
            clone = Path(temp) / "clean"
            subprocess.run(["git", "clone", "--quiet", "--no-local", str(self.root), str(clone)], check=True)
            self.assertEqual(validate(clone), [])
            target = clone / "signoffs/records" / names[0]
            r = read_json(target)
            for forged in (unrelated, "e"*40):
                r["provenance"]["commit"] = forged
                target.write_text(json_text(r))
                self.assertTrue(validate(clone))
            r["provenance"]["commit"] = submission
            target.write_text(json_text(r))
            (clone / ".git").rename(clone / "detached-test-metadata")
            self.assertIn("Git checkout", validate(clone)[0])


if __name__ == "__main__":
    unittest.main()
