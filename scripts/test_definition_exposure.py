"""A root's implementation must never leak into the KH4 statement measurement."""
import unittest
from definition_exposure import make_edition


class ExposureTest(unittest.TestCase):
    def test_statement_type_unfolding_and_mathlib_boundary(self):
        graph = {
            "root": ("Main", "definition", ["project"], ["rootBody"], 4),
            "project": ("Lib.Core", "definition", ["formation"], ["boundary", "opaque"], 5),
            "formation": ("Init.Core", "inductive", ["prereq"], [], 6),
            "prereq": ("Init.Core", "definition", [], [], 7),
            "boundary": ("Mathlib.Example", "definition", [], ["behindMathlib"], 8),
            "opaque": ("New.Types", "opaque", ["prereq"], [], 9),
        }
        ref = ("grh/src/Main.lean", 4, "root", "hash")
        data = make_edition([ref], graph, ({}, {"project": ["R14"]}))
        constants = data["constants"]
        result = data["anchors"][0]
        self.assertEqual({constants[i]["name"] for i in result["definition_ids"]}, {"project", "prereq"})
        self.assertEqual([constants[i]["name"] for i in result["opaque_boundary_ids"]], ["opaque"])
        self.assertEqual(next(c for c in constants if c["name"] == "project")["lib_matching_rows"],
                         {"named_in_definitions_column": ["R14"]})
