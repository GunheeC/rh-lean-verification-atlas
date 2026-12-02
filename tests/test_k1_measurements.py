"""The native export and the monthly clean rebuild have independent evidence."""
from copy import deepcopy
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from feasibility import machine_evidence
from k1_macos import checker_commands
from k1_measurements import RECEIPT, validate_k1
from kernel_week import latest_k1, weekly_kernel
from machine_monthly import CHECKERS, blank_checker
from weekly_records import ROOT, json_text, read_json


class NativeK1Tests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        targets = self.root / "targets/targets.json"
        targets.parent.mkdir()
        targets.write_bytes((ROOT / "targets/targets.json").read_bytes())
        pin = read_json(targets)["targets"]["G"]
        rows = [{"name": name, "command": cmd, "status": "passed", "cause": None, "exit_code": 0,
                 "wall_seconds": 1, "peak_rss_bytes": 1_000_000} for name, cmd in checker_commands()]
        self.receipt = {
            "schema_version": 1, "provenance": "ai", "target_commit": pin["commit"],
            "mathlib_commit": pin["mathlib_commit"], "toolchain": "leanprover/lean4:" + pin["lean"],
            "date": "2026-12-02", "completed_at": "2026-12-03T00:30:00Z",
            "rss_limit_bytes": 28_000_000_000, "host": {"memory_bytes": 34_359_738_368},
            "export": {"roots": ["Main"], "scope": "all-exportable-declarations", "command": ["leanexport", "Main"],
                       "status": "completed", "size_bytes": 1234, "sha256": "a" * 64,
                       "wall_seconds": 1, "peak_rss_bytes": 1_000_000},
            "measurements": rows, "status": "passed"}
        (self.root / RECEIPT).parent.mkdir(parents=True)
        self.skipped = dict(status="not-run", cause="No complete export", exit_code=None,
                            wall_seconds=None, peak_rss_bytes=None)

    def test_receipt_date_and_raw_digest_bind_the_ledgers_without_crediting_m2(self):
        file = self.root / RECEIPT
        file.write_text(json_text(self.receipt))
        self.assertEqual(latest_k1(self.root, "2026-12-01", [])["status"], "not-run")
        result = latest_k1(self.root, "2026-12-02", [])
        self.assertEqual(result["status"], "passed")
        file.write_bytes(file.read_bytes() + b"\n")
        self.assertNotEqual(result["sha256"], latest_k1(self.root, "2026-12-02", [])["sha256"])
        item = machine_evidence(self.root, {"2026-W49": {"edition_sha256": "fixture"}}, "2026-12-02")["2026-W49"]
        self.assertEqual(item["m2"], "not-run")
        self.assertEqual(item["k1"]["method"], "bounded-native")

    def test_incomplete_export_has_no_fictional_hash_or_passing_external_checker(self):
        receipt = deepcopy(self.receipt)
        receipt["status"] = "partial"
        receipt["export"].update(status="failed")
        for r in receipt["measurements"]:
            r.update(self.skipped)
        with self.assertRaisesRegex(ValueError, "final artifact digest"):
            validate_k1(self.root, receipt)
        receipt["export"].update(size_bytes=None, sha256=None)
        validate_k1(self.root, receipt)
        receipt["measurements"][2] = self.receipt["measurements"][2]
        with self.assertRaisesRegex(ValueError, "without its Main export"):
            validate_k1(self.root, receipt)

    def test_checker_rows_are_bound_to_the_recorded_export(self):
        receipt = self.receipt
        receipt["measurements"][1]["command"][-1] = "other.ndjson"
        with self.assertRaisesRegex(ValueError, "commands or export inputs"):
            validate_k1(self.root, receipt)

    def test_timed_interruption_and_deferred_checkers_have_distinct_evidence(self):
        receipt = self.receipt
        receipt["status"] = "partial"
        rows = receipt["measurements"]
        rows[2].update(status="incomplete", exit_code=-15, cause="Owner time limit")
        for row in rows[3:]:
            row.update(self.skipped, cause="Deferred to monthly Linux M2")
        validate_k1(self.root, receipt)
        (self.root / RECEIPT).write_text(json_text(receipt))
        ledger = latest_k1(self.root, receipt["date"], [])
        self.assertEqual(ledger["checkers"][2]["status"], "incomplete")
        self.assertEqual(ledger["checkers"][2]["peak_rss_bytes"], 1_000_000)
        self.assertIsNone(ledger["checkers"][3]["elapsed_seconds"])
        rows[2].update(exit_code=None, peak_rss_bytes=None, observed_peak_rss_bytes=850_000,
                       rss_observation_started_at="2026-12-02T11:26:44Z",
                       rss_observation_ended_at="2026-12-02T11:26:45Z")
        (self.root / RECEIPT).write_text(json_text(receipt))
        observation = latest_k1(self.root, receipt["date"], [])["checkers"][2]
        self.assertIsNone(observation["peak_rss_bytes"])
        self.assertIsNone(observation["exit"])
        self.assertEqual(observation["observed_peak_rss_bytes"], 850_000)
        rows[2]["observed_peak_rss_bytes"] = None
        with self.assertRaisesRegex(ValueError, "missing sampled RSS"):
            validate_k1(self.root, receipt)
        rows[2]["exit_code"] = 0
        with self.assertRaisesRegex(ValueError, "outcome disagrees"):
            validate_k1(self.root, receipt)
        rows[2].update(exit_code=-15, wall_seconds=0)
        with self.assertRaisesRegex(ValueError, "observed runtime"):
            validate_k1(self.root, receipt)

    def test_frozen_packet_rejects_replacement_or_removal_of_its_dated_receipt(self):
        source = self.root / RECEIPT
        source.write_text(json_text(self.receipt))
        folder = self.root / "weekly/2026-W49"
        folder.mkdir(parents=True)
        meta = {"status": "draft", "target_commit": self.receipt["target_commit"]}
        with patch("kernel_week.current_meta", return_value=meta):
            ledger = weekly_kernel(folder, self.receipt["date"])
            (folder / "kernel.json").write_text(json_text(ledger))
            source.write_bytes(source.read_bytes() + b"\n")
            with self.assertRaisesRegex(ValueError, "K1 receipt bound to this packet has changed"):
                weekly_kernel(folder, self.receipt["date"])
            source.unlink()
            with self.assertRaisesRegex(ValueError, "K1 receipt bound to this packet has changed"):
                weekly_kernel(folder, self.receipt["date"])

    def test_a_failed_monthly_rebuild_is_not_a_kernel_observation(self):
        (self.root / RECEIPT).write_text(json_text(self.receipt))
        monthly = {"date": "2026-12-04", "completed_at": "2026-12-04T17:10:00Z", "status": "failed",
                   "checkers": [blank_checker(name) for name in CHECKERS]}
        self.assertEqual(latest_k1(self.root, monthly["date"], [monthly])["method"], "bounded-native")
        monthly["checkers"][0].update(status="failed", exit=2, elapsed_seconds=1, peak_rss_bytes=500)
        latest = latest_k1(self.root, monthly["date"], [monthly])
        self.assertEqual((latest["method"], latest["status"]), ("monthly-sandbox", "partial"))

    def test_limits_skip_paranoid_and_preserve_missing_values(self):
        receipt = self.receipt
        receipt["status"] = "partial"
        r = receipt["measurements"][2]
        r.update(status="resource-limit", cause="28 GB monitor threshold", exit_code=137, peak_rss_bytes=28_000_001_000)
        with self.assertRaisesRegex(ValueError, "all individual checks to fit"):
            validate_k1(self.root, receipt)
        receipt["measurements"][-1].update(self.skipped)
        validate_k1(self.root, receipt)
        receipt["measurements"][-1]["peak_rss_bytes"] = 0
        with self.assertRaisesRegex(ValueError, "unrun checker has measurements"):
            validate_k1(self.root, receipt)
