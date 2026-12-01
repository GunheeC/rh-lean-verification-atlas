"""Source-only regression checks for the Round 14 literature register."""
import csv
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

import lib_matching as lm


class MatchingTests(unittest.TestCase):
    def rows(self):
        with (lm.ROOT / 'progress/lib_matching.csv').open(encoding='utf-8', newline='') as f:
            return list(csv.DictReader(f))

    def test_duplicate_titles_and_edition_row_identity(self):
        rows = self.rows()
        milne = [r for r in rows if r['cited_source_as_given'] == 'Milne, Étale Cohomology']
        self.assertEqual([r['row_id'] for r in milne], ['R164', 'R165', 'R166'])
        self.assertNotEqual(milne[0]['listed_modules'], milne[1]['listed_modules'])
        with self.assertRaisesRegex(ValueError, 'Upstream coverage'):
            lm.verify([r for r in rows if r['row_id'] != 'R165'], lm.ROOT)

    def test_human_fields_and_named_boundaries(self):
        rows = self.rows()
        rows[0]['judge'] = 'draft'
        with self.assertRaisesRegex(ValueError, 'draft evidence state'):
            lm.verify(rows, lm.ROOT)
        rows[0]['judge'] = ''
        with self.assertRaisesRegex(ValueError, 'Missing RH.1 Lib theorem'):
            lm.verify([r for r in rows if r['row_id'] != 'L-New.IsPolar.landau'], lm.ROOT)

    def test_header_context_and_nested_assignment(self):
        text = ('namespace New\n'
                'variable {P : Type}\n'
                'lemma exampleName (p : P) (h : (let n := 0; n) = 0) : True := by trivial\n'
                'end New\n')
        c = lm.Corpus({'grh/src/Lib/Test.lean': text})
        d = c.theorem('Lib/Test', 'exampleName')
        self.assertEqual(c.header(d), text.splitlines()[2].split(' := by')[0])
        self.assertEqual(d.variables, ('variable {P : Type}',))
        self.assertEqual(d.name, 'New.exampleName')
        other = lm.Corpus({'grh/src/Lib/Test.lean': text.replace('P : Type','P : Prop')})
        d2 = other.theorem('Lib/Test', 'exampleName')
        self.assertEqual(c.header(d), other.header(d2))
        self.assertNotEqual(c.context_hash(d), other.context_hash(d2))

    def test_offline_fingerprint_rejects_a_changed_source_anchor(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            (root / 'progress').mkdir()
            shutil.copytree(lm.ROOT / 'skeleton/nodes', root / 'skeleton/nodes')
            for ext in ('csv', 'md', 'sha256'):
                name = 'lib_matching.' + ext
                shutil.copyfile(lm.ROOT / 'progress' / name, root / 'progress' / name)
            rows = self.rows()
            rows[0]['statement_sha256'] = '0' * 64
            (root / 'progress/lib_matching.csv').write_text(lm.csv_text(rows), encoding='utf-8')
            # Changing the rendered Markdown as well must still fail the offline check.
            (root / 'progress/lib_matching.md').write_text(lm.markdown(rows), encoding='utf-8')
            result = subprocess.run([sys.executable, str(lm.ROOT / 'scripts/lib_matching.py'),
                                     '--check', '--root', str(root)], capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn('source-generated CSV digest', result.stderr)


if __name__ == '__main__':
    unittest.main()
