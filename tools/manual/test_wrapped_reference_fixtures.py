"""Authored paragraph-local wrapped-code reference checks only."""
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_manual as checker

class WrappedReferenceFixtures(unittest.TestCase):
    def check(self, body, source=False):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            if source:
                (root / 'protocol').mkdir()
                (root / 'protocol' / 'authored.md').write_text('# Authored\n', encoding='utf-8')
            mf = checker.ManualFile(root / 'manual' / '01-example.md', 'manual/01-example.md',
                                    kind='front', status='draft', number='1',
                                    lines=['# 1 Example', '## 1.1 Present', '', *body.splitlines()])
            report = checker.Report()
            cited = checker.check_files(root, [mf], report)
            return report.errors, cited

    def test_complete_wrapped_code_does_not_create_cross_references(self):
        for body in ('Example ``literal | prose\n§9.9 only``.',
                     'Example `literal\n§9.9 only`.',
                     'Example ``literal ` tick\n§9.9 only`` and → §1.1.',
                     'Example ```literal `` pair\nApp. E#99 only```.'):
            with self.subTest(body=body):
                self.assertEqual(self.check(body)[0], [])

    def test_missing_real_prose_keeps_its_physical_line(self):
        errors, _ = self.check('Example ``literal\n§1.1 only`` and → §9.9.')
        self.assertTrue(any(':5: cross-reference §9.9 does not resolve' in e for e in errors))

    def test_blank_paragraph_boundary_does_not_hide_prose(self):
        errors, _ = self.check('Unmatched ``literal\n\n§9.9 prose``.')
        self.assertTrue(any(':6: cross-reference §9.9 does not resolve' in e for e in errors))

    def test_existing_fence_and_comment_exclusions_stay_separate(self):
        body = '```text\n§9.9\n```\n\n<!--\nApp. E#99\n-->\n\nReal → §1.1.'
        self.assertEqual(self.check(body)[0], [])

    def test_block_boundaries_do_not_hide_real_missing_references(self):
        for body in ('1) First ``literal\n2) Real §9.9``.',
                     'First ``literal\n---\nReal §9.9``.',
                     '- First ``literal\n- Real §9.9``.',
                     '> First ``literal\nReal §9.9``.',
                     'First ``literal\n    Indented boundary\nReal §9.9``.',
                     'First ``literal\n<div>\nReal §9.9``.'):
            with self.subTest(body=body):
                self.assertTrue(any('§9.9 does not resolve' in e for e in self.check(body)[0]))

    def test_table_separator_without_outer_pipes_stops_masking(self):
        body = 'Header ``literal | Other\n--- | ---\nReal §9.9`` | Value'
        errors, _ = self.check(body)
        self.assertTrue(any(':6: cross-reference §9.9 does not resolve' in e for e in errors))

    def test_table_body_rows_do_not_share_inline_code_delimiters(self):
        body = 'Header | Other\n--- | ---\nRow ``literal | Value\nReal §9.9`` | Value'
        errors, _ = self.check(body)
        self.assertTrue(any(':7: cross-reference §9.9 does not resolve' in e for e in errors))

    def test_outer_pipe_separator_keeps_unprefixed_body_rows_separate(self):
        body = '| Header | Other |\n| --- | --- |\nRow ``literal | Value\nReal \u00a79.9`` | Value'
        errors, _ = self.check(body)
        self.assertTrue(any(':7: cross-reference \u00a79.9 does not resolve' in e for e in errors))

    def test_original_physical_citation_is_still_collected(self):
        errors, cited = self.check('Example ``literal\n§9.9 only`` and [doc] (protocol/authored.md).', source=True)
        self.assertEqual(errors, [])
        self.assertEqual(cited, {'protocol/authored.md': {'1'}})


    def test_unclosed_tilde_fence_keeps_reference_literal(self):
        errors, _ = self.check('First ``literal\n~~~\nReal \u00a79.9``.')
        self.assertEqual(errors, [])

if __name__ == '__main__':
    unittest.main()
