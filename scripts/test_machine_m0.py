"""Exercise M0 against small local Git objects; no network, Lean, or owner data."""
from copy import deepcopy
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from machine_m0 import TOP_FILES, check_week, hosted_sources, validate_m0_evidence
from weekly_records import digest, finalize_packet, json_text


class SourceIntegrityTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "atlas"
        self.g = Path(temp.name) / "source"
        self.g.mkdir()
        self.week = "2001-W01"
        self.folder = self.root / "weekly" / self.week
        self.folder.mkdir(parents=True)
        self.target = self.root / "targets"
        (self.target / "G").mkdir(parents=True)
        self.repo = "https://github.com/example/readable"
        self.base = b"def fixture : True := True.intro\n"
        self.extra = "grh/src/Fixture.lean"
        for name in (*TOP_FILES, self.extra):
            f = self.g / name
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_bytes(self.base)
        subprocess.run(["git", "init", "-q", str(self.g)], check=True)
        self.git("add", ".")
        self.git("commit", "-qm", "fixture")
        self.pin = self.git("rev-parse", "HEAD").decode().strip()
        for module in ("weekly_records", "machine_m0"):
            patcher = patch(module + ".PIN", self.pin)
            patcher.start()
            self.addCleanup(patcher.stop)
        self.mathpin = "f" * 40
        self.cacheroot = Path(temp.name) / "cache"
        self.other = self.cacheroot / "Mathlib" / "Mathlib" / "Fixture.lean"
        self.other.parent.mkdir(parents=True)
        self.other.write_bytes(self.base)
        mathrepo = "https://github.com/example/mathlib"
        original = "https://github.com/example/original"
        pins = {"current_target": "G", "mathlib_repository": mathrepo,
                "targets": {"G": {"commit": self.pin, "repository": self.repo, "mathlib_commit": self.mathpin},
                            "O": {"commit": "b"*40, "repository": original, "archive_blobs": {}, "mathlib_commit": "c"*40}}}
        (self.target / "targets.json").write_text(json_text(pins))
        self.registry = {f"{self.repo}/blob/{self.pin}/{name}": {"sha256": digest(self.base), "lines": 1}
                         for name in (*TOP_FILES, self.extra)}
        self.registry[f"{mathrepo}/blob/{self.mathpin}/Mathlib/Fixture.lean"] = {"sha256": digest(self.base), "lines": 1}
        (self.target / "G/cited_files.json").write_text(json_text({"files": self.registry}))
        self.meta = {"week": self.week, "target": "G", "target_commit": self.pin, "estimated_hours": 1,
                     "units": ["G-001"], "status": "draft",
                     "steps": [{"id": "G-001-S1", "kind": "definition-unfolding", "ranges": [
                         {"source": role, "path": path, "start": 1, "end": 1, "sha256": digest(self.base)}
                         for role, path in (("G", self.extra), ("Mathlib", "Mathlib/Fixture.lean"))]}]}
        for name in ("PACKET.md", "PACKET.ko.md"):
            (self.folder/name).write_text("<!-- step G-001-S1 -->\nfixture\n<!-- /step -->\n")
        finalize_packet(self.folder, self.meta)

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.g), "-c", "user.name=Temporary Reader", "-c",
                                        "user.email=fixture.invalid", "-c", "commit.gpgsign=false", *args])

    def check(self, **options):
        return check_week(self.root, self.week, self.g, source_cache=self.cacheroot, **options)

    def test_success_and_record_validation(self):
        receipt = self.check()
        self.assertEqual(receipt["range_count"], 2)
        self.assertEqual(set(receipt["top_files"]), set(TOP_FILES))
        self.assertIsNone(receipt["upstream_main"]["moved"])
        validate_m0_evidence(self.folder, receipt)
        self.assertEqual(len(list(hosted_sources(self.root, self.week))), 1)
        for key in ("ranges", "top_files"):
            bad = deepcopy(receipt)
            if key == "ranges":
                bad[key].pop()
            else:
                del bad[key][TOP_FILES[0]]
            with self.subTest(key=key), self.assertRaises(ValueError):
                validate_m0_evidence(self.folder, bad)

    def test_upstream_move_is_informational(self):
        receipt = self.check(upstream_main="d"*40)
        self.assertTrue(receipt["upstream_main"]["moved"])
        self.assertEqual(receipt["status"], "passed")

    def test_wrong_head_rejected(self):
        self.git("commit", "--allow-empty", "-qm", "other")
        with self.assertRaisesRegex(ValueError, "HEAD"):
            self.check()

    def test_every_top_file_and_extra_cited_file_read_from_worktree(self):
        for name in (*TOP_FILES, self.extra):
            with self.subTest(name=name):
                f = self.g/name
                f.write_bytes(b"changed\n")
                with self.assertRaisesRegex(ValueError, "differs from pin"):
                    self.check()
                f.write_bytes(self.base)

    def test_hosted_source_tampering_rejected(self):
        self.other.write_bytes(b"bad\n")
        with self.assertRaisesRegex(ValueError, "Whole-file"):
            self.check()

    def test_wrong_range_rejected_even_with_consistent_packet_hash(self):
        self.meta["steps"][0]["ranges"][0]["sha256"] = "0"*64
        finalize_packet(self.folder, self.meta)
        with self.assertRaisesRegex(ValueError, "range differs"):
            self.check()


if __name__ == "__main__":
    unittest.main()
