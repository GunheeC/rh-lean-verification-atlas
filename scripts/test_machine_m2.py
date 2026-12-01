"""Monthly and weekly kernel evidence tests; only synthetic subprocesses/receipts are used."""
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import kernel_week
import machine_monthly as m


class MonthlyTests(unittest.TestCase):
    def fixture(self):
        ax = "".join(f"'{n}' depends on axioms: [propext]\n" for n in sorted(m.EXPORTS))
        commands = [{"command": args, "exit": 0, "seconds": 1.25, "output_sha256": m.fingerprint(raw.encode())}
                    for args, raw in ((["lean", "--version"], "fixture"), (m.BUILD, ""),
                                      (m.QUERY, ax), (m.PARANOID, "fixture"))]
        rows = [dict(checker=n, status="passed", exit=0, elapsed_seconds=1.125, peak_rss_bytes=1024) for n in m.CHECKERS]
        return dict(stage="M2", target_commit=m.PIN, toolchain=m.TOOLCHAIN, status="passed", failure=None,
                    started_at="2000-01-01T10:00:00Z", completed_at="2000-01-01T11:00:00Z", date="2000-01-01",
                    commands=commands, rebuild=dict(status="passed", date="2000-01-01"),
                    module_inventory_sha256=m.MAIN_MODULES_SHA, axiom_output=ax, axioms=m.parse_axioms(ax), checkers=rows)

    def test_pass_needs_every_checker_rebuild_and_axiom_receipt(self):
        verified = self.fixture()
        m.validate_monthly(verified)
        for change in (lambda r: r["checkers"].pop(), lambda r: r["checkers"][2].update(peak_rss_bytes=None),
                       lambda r: r["checkers"][0].update(elapsed_seconds=-1), lambda r: r["commands"].pop(),
                       lambda r: r["axioms"].clear(), lambda r: r["commands"][1].update(exit=1),
                       lambda r: r.update(module_inventory_sha256="0"*64)):
            row = deepcopy(verified)
            change(row)
            with self.assertRaises(ValueError):
                m.validate_monthly(row)

    def test_failed_attempt_retains_unmeasured_checker(self):
        row = self.fixture()
        row.update(status="failed", failure="Synthetic checker aborted.")
        row["checkers"][-1] = m.blank_checker(m.CHECKERS[-1])
        row["commands"][-1]["exit"] = 1
        m.validate_monthly(row)
        row["checkers"][-1]["peak_rss_bytes"] = 0
        with self.assertRaises(ValueError):
            m.validate_monthly(row)

    def test_dependency_resolution_stays_offline(self):
        with patch("machine_monthly.os.execv", side_effect=RuntimeError("synthetic exec")) as invoke:
            with self.assertRaisesRegex(RuntimeError, "synthetic"):
                m.measure_sandbox("/fixture/bwrap", "/unused", ["--unshare-all", "--share-net", "--", "lake", "resolve-deps"])
        self.assertEqual(invoke.call_args.args[1], ["/fixture/bwrap", "--unshare-all", "--", "lake", "resolve-deps"])

    def test_weekly_snapshot_independent_of_m0(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder = root / "weekly/2000-W01"
            folder.mkdir(parents=True)
            brief = root / kernel_week.PROPOSAL_DIR / "2000-01-01.md"
            brief.parent.mkdir(parents=True)
            brief.write_text("synthetic benchmark draft")
            with patch("kernel_week.current_meta", return_value={"target_commit": m.PIN, "status":"draft"}), \
                 patch("kernel_week.monthly_records", return_value=[self.fixture()]):
                before = kernel_week.weekly_kernel(folder, "1999-12-31")
                after = kernel_week.weekly_kernel(folder, "2000-01-01")
                (brief.parent / "2000-01-02.md").write_text("revised fixture proposal")
                self.assertEqual(kernel_week.weekly_kernel(folder, "2000-01-01"), after)
                self.assertNotEqual(kernel_week.weekly_kernel(folder, "2000-01-02")["k2"]["sha256"], after["k2"]["sha256"])
            self.assertEqual(before["k1"]["status"], "not-run")
            self.assertEqual(before["k2"]["status"], "not-run")
            self.assertTrue(all(r["peak_rss_bytes"] is None for r in before["k1"]["checkers"]))
            self.assertEqual(after["k1"]["status"], "passed")
            self.assertEqual(after["k1"]["checkers"], self.fixture()["checkers"])
            self.assertIsNone(after["k2"]["submitted_at"])


if __name__ == "__main__":
    unittest.main()
