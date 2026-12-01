import unittest

from kernel_guide import PREFIX, cite


class KernelReferences(unittest.TestCase):
    def test_exact_path_and_inclusive_range(self):
        self.assertEqual(cite(PREFIX+'Lean4Lean/TypeChecker.lean#L48-L52'),
                         ('Lean4Lean/TypeChecker.lean',48,52))

    def test_moving_ref_or_reversed_range_is_rejected(self):
        for bad in (PREFIX.replace('/blob/', '/tree/')+'README.md#L1',
                    PREFIX+'../README.md#L1', PREFIX+'README.md#L9-L5'):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                cite(bad)
