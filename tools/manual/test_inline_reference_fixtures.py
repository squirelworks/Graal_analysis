"""Validator reference fixtures only: no manual/source corpus or renderer."""
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_manual as checker

class InlineReferenceFixtures(unittest.TestCase):
    def findings(self, body):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            mf = checker.ManualFile(root / 'manual' / '01-example.md', 'manual/01-example.md',
                                    kind='front', status='draft', number='1',
                                    lines=['# 1 Example', '## 1.1 Present', '', body])
            report = checker.Report()
            checker.check_files(root, [mf], report)
            return report.errors

    def test_complete_code_spans_do_not_become_references(self):
        for body in ('Example `§9.9`.', 'Example ``§9.9``.',
                     'Example ``literal ` tick §9.9``.',
                     'Example ```literal `` pair §9.9```.',
                     'Example ``App. E#99`` and → §1.1.'):
            with self.subTest(body=body):
                self.assertEqual(self.findings(body), [])

    def test_real_or_unmatched_prose_references_still_fail(self):
        for body in ('Real → §9.9.', 'Example ``§1.1`` and real → §9.9.',
                     'Unmatched `` then → §9.9.', r'Literal \` then → §9.9.'):
            with self.subTest(body=body):
                self.assertTrue(any('§9.9 does not resolve' in item for item in self.findings(body)))

    def test_present_prose_reference_remains_valid(self):
        self.assertEqual(self.findings('Real → §1.1.'), [])

if __name__ == '__main__':
    unittest.main()
