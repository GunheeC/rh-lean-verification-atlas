"""Weekly declaration, replay and release regressions on an isolated artificial packet."""
from contextlib import ExitStack, redirect_stderr, redirect_stdout
from copy import deepcopy
import io
import json
from pathlib import Path
import shutil
import unittest
from unittest.mock import patch

import machine_m1 as m1
import test_machine_m0
from weekly_machine import machine_record, write_stage
from weekly_records import ROOT, finalize_packet, json_text


class WeeklyInspectionTests(unittest.TestCase):
    def setUp(self):
        fixture = test_machine_m0.SourceIntegrityTests()
        self.addCleanup(fixture.doCleanups)
        fixture.setUp()
        self.fx, self.folder = fixture, fixture.folder
        stack = self.enterContext(ExitStack())
        stack.enter_context(patch("machine_lock.LOCK_DIRECTORY", fixture.root))
        for mod in ("weekly_machine", "machine_m1"):
            stack.enter_context(patch(mod + ".PIN", fixture.pin))
        stack.enter_context(patch("machine_m1.preflight", return_value=(fixture.g, {})))
        stack.enter_context(patch("machine_m1.machine_host", return_value={"model": "fixture", "memory_bytes": 100}))
        stack.enter_context(patch("machine_m1.execute", side_effect=self.execute))
        stack.enter_context(redirect_stdout(io.StringIO()))
        stack.enter_context(redirect_stderr(io.StringIO()))
        probe = Path("targets/G/checks/WeekCheck.lean")
        (fixture.root / probe.parent).mkdir()
        shutil.copyfile(ROOT / probe, fixture.root / probe)
        self.private = "_private.Main.0.localInput"
        self.scope = dict(schema_version=1, week=self.folder.name, import_module="Main",
                          declarations=[dict(names=["toyResult"], module="Main", reason="Synthetic statement.")],
                          additional_inputs=[dict(names=[self.private], reason="Imported private lemma.")],
                          routine_modules={"Init": "Logical primitives."}, packet_statements=["toyResult"])
        self.row = dict(name="toyResult", module="Main", kind="theorem", type="True", display_type="True", axioms=[],
                        has_value=True, type_constants=[dict(name="True", module="Init.Prelude")],
                        value_constants=[dict(name=self.private, module="Main")])
        self.replay = "replaying Main\n"
        self.replay_code = 0
        self.record_scope()

    def record_scope(self):
        (self.folder / "machine_inputs.json").write_text(json_text(self.scope))
        finalize_packet(self.folder, self.fx.meta)
        write_stage(self.folder, "m0", self.fx.check())

    def execute(self, cmd, project, env, source=None):
        code = 0
        if cmd == m1.VERSION_CMD:
            out = "Lean (version 4.35.0, fixture)\n"
        elif cmd == m1.PROBE_CMD:
            self.assertIn("#check @toyResult\n#print axioms toyResult\n#week_decl toyResult", source)
            ax = self.row["axioms"]
            result = "depends on axioms: [" + ", ".join(ax) + "]" if ax else "does not depend on any axioms"
            out = f"toyResult : True\n'toyResult' {result}\n"
            out += "WEEK_DECL " + json.dumps(self.row) + "\n"
        else:
            self.assertEqual(cmd, m1.replay_command("Main"))
            out, code = self.replay, self.replay_code
        return dict(command=cmd, exit=code, elapsed_seconds=0.01, stdout=out, stderr="")

    def run_week(self):
        return m1.run(self.folder, self.fx.g)

    def test_complete_run_through_receipt_and_generated_statement(self):
        self.assertTrue(self.run_week())
        record = machine_record(self.folder)
        self.assertEqual(record["machine"], "passed")
        self.assertEqual(record["m1"]["modules"], [{"module": "Main", "status": "passed"}])
        self.assertIn("toyResult : True", (self.folder / "M1_TYPES.md").read_text())
        (self.folder / "M1_TYPES.md").write_text("unrelated statement")
        with self.assertRaises(ValueError):
            machine_record(self.folder)

    def test_release_requires_current_scope_and_current_bilingual_packet(self):
        self.assertTrue(self.run_week())
        self.scope["declarations"][0]["reason"] = "Revised fixture scope"
        (self.folder / "machine_inputs.json").write_text(json_text(self.scope))
        with self.assertRaisesRegex(ValueError, "scope changed"):
            machine_record(self.folder)
        with (self.folder / "PACKET.ko.md").open("a") as out:
            out.write("fixture translation revision\n")
        with self.assertRaisesRegex(ValueError, "superseded"):
            machine_record(self.folder)

    def test_public_status_cannot_be_set_on_m0_only(self):
        from weekly_records import current_meta
        meta = current_meta(self.folder)
        for status in ("released", "verdicts-received", "recorded"):
            with self.subTest(status=status):
                with self.assertRaisesRegex(ValueError, "machine: passed"):
                    machine_record(self.folder, {**meta, "status":status})

    def test_an_unlisted_private_direct_input_blocks_release_until_declared(self):
        self.scope["additional_inputs"].clear()
        self.record_scope()
        self.assertFalse(self.run_week())
        failed = machine_record(self.folder)
        self.assertIn(self.private, failed["m1"]["error"])
        self.assertEqual(failed["machine"], "failed")
        self.scope["additional_inputs"].append(dict(names=[self.private], reason="Named private lemma in the proof."))
        self.record_scope()
        self.assertTrue(self.run_week())

    def test_type_constants_are_also_part_of_the_inventory(self):
        self.row["type_constants"].append(dict(name="Unlisted", module="New.Statement"))
        self.assertFalse(self.run_week())
        self.assertIn("type_constants", machine_record(self.folder)["m1"]["error"])

    def test_hidden_value_sorry_and_prefix_only_replay_each_fail(self):
        self.row["has_value"] = False
        self.assertFalse(self.run_week())
        self.row["has_value"] = True
        self.row["axioms"] = ["sorryAx"]
        self.assertFalse(self.run_week())
        self.row["axioms"] = []
        self.replay = "replaying Main.Descendant\n"
        self.assertFalse(self.run_week())
        self.replay, self.replay_code = "replaying Main\n", 1
        self.assertFalse(self.run_week())

    def test_type_hash_and_transcript_inventory_are_recomputed(self):
        self.assertTrue(self.run_week())
        actual = machine_record(self.folder)
        for field in ("declarations", "modules", "commands"):
            bad = deepcopy(actual)
            bad["m1"][field].pop()
            with self.subTest(field=field), self.assertRaises(ValueError):
                m1.validate_m1_evidence(self.folder, bad)
        actual["m1"]["declarations"][0]["type_sha256"] = "0"*64
        with self.assertRaisesRegex(ValueError, "transcript"):
            m1.validate_m1_evidence(self.folder, actual)

    def test_target_modules_cannot_be_exempted_wholesale(self):
        self.scope["routine_modules"]["New"] = "Unsupported exclusion"
        self.record_scope()
        with self.assertRaisesRegex(ValueError, "routine"):
            m1.load_scope(self.folder)


if __name__ == "__main__":
    unittest.main()
