"""Authored source-only table content-preservation controls."""
import unittest
import build_manual as bm

class SourceOnlyTables(unittest.TestCase):
    def test_sole_source_column_keeps_description_and_marker(self):
        bib = bm.Bibliography()
        out = bm.move_sources('| Source |\n| --- |\n| documented exception [bin] (notes/a.md) |\n', bib)
        self.assertIn('| Source |', out)
        self.assertIn('documented exception', out)
        self.assertIn('href="#src-1"', out)
        self.assertEqual(bib.number, {'notes/a.md': 1})

    def test_all_source_columns_have_a_remaining_destination(self):
        bib = bm.Bibliography()
        out = bm.move_sources('| Source | Sources |\n| --- | --- |\n| first [bin] (notes/a.md) | second [inf] (notes/b.md) |\n', bib)
        self.assertIn('first', out)
        self.assertIn('second', out)
        self.assertIn('href="#src-1"', out)
        self.assertIn('href="#src-2"', out)
        self.assertEqual(set(bib.number), {'notes/a.md', 'notes/b.md'})

    def test_ordinary_citation_column_is_still_removed(self):
        out = bm.move_sources('| Rule | Source |\n| --- | --- |\n| ordinary | [bin] (notes/a.md) |\n', bm.Bibliography())
        self.assertEqual(out.splitlines()[0], '| Rule |')
        self.assertIn('ordinary', out)
        self.assertIn('href="#src-1"', out)

    def test_descriptive_source_column_is_still_kept(self):
        out = bm.move_sources('| Source | Value |\n| --- | --- |\n| lava | 1 |\n', bm.Bibliography())
        self.assertEqual(out.splitlines()[0], '| Source | Value |')
        self.assertIn('lava', out)

    def test_short_source_rows_keep_description_and_citation(self):
        bib = bm.Bibliography()
        out = bm.move_sources('| Source | Sources |\n| --- | --- |\n| short [bin] (notes/a.md) |\n| first [bin] (notes/b.md) | second [inf] (notes/c.md) |\n', bib)
        rows = out.splitlines()
        self.assertIn('short', rows[2])
        self.assertIn('href="#src-1"', rows[2])
        self.assertEqual(set(bib.number), {'notes/a.md', 'notes/b.md', 'notes/c.md'})

    def test_short_descriptive_row_survives_selected_columns(self):
        bib = bm.Bibliography()
        out = bm.move_sources('| Source | Sources |\n| --- | --- |\n| plain description |\n| first [bin] (notes/a.md) | second [inf] (notes/b.md) |\n', bib)
        self.assertIn('plain description', out.splitlines()[2])
        self.assertIn('href="#src-1"', out)
        self.assertIn('href="#src-2"', out)
