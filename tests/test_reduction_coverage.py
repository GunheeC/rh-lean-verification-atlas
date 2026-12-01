import unittest

from reduction_coverage import summarize


class ReductionCoverage(unittest.TestCase):
    def test_overlap_does_not_double_count(self):
        got = summarize(10, [('A', 'open', 1, 5), ('B', 'drafted', 3, 7),
                             ('C', 'statement-only', 7, 8)])
        self.assertEqual(got, dict(assigned=8, drafted=5, open_only=2, statement_only=1,
                                   unassigned=[[9, 10]]))

    def test_out_of_file_is_rejected(self):
        with self.assertRaises(ValueError):
            summarize(5, [('A', 'drafted', 2, 6)])
