import unittest
import build_manual as bm

class TableCodeCells(unittest.TestCase):
    def test_equal_run_lengths_preserve_literal_pipes(self):
        for cell in ('`left|right`', '``left|right``', '```left`|right```', '``left`|right``'):
            with self.subTest(cell=cell):
                self.assertEqual(bm.split_row('| ' + cell + ' | ordinary |'), [cell, 'ordinary'])

    def test_unmatched_run_does_not_swallow_real_columns(self):
        self.assertEqual(bm.split_row('| ``open | ordinary |'), ['``open', 'ordinary'])

    def test_ordinary_and_escaped_pipes(self):
        self.assertEqual(bm.split_row(r'| left\|right | ordinary |'), [r'left\|right', 'ordinary'])
        self.assertEqual(bm.split_row('| left | ordinary |'), ['left', 'ordinary'])

    def test_transform_preserves_code_text_and_citation_alignment(self):
        for source in ('ordinary', '[bin] (notes/a.md)'):
            with self.subTest(source=source):
                md = '| Value | Source |\n| --- | --- |\n| ``left|right`` | ' + source + ' |\n'
                bib = bm.Bibliography()
                out = bm.move_sources(md, bib)
                self.assertIn('``left|right``', out)
                self.assertNotIn('``left | right``', out)
                if source != 'ordinary':
                    self.assertIn('href="#src-1"', out)
                    self.assertEqual(bib.number, {'notes/a.md': 1})
                else:
                    self.assertIn('ordinary', out)
                    self.assertEqual(bib.number, {})
