"""Authored title/search fixtures; no corpus or listener."""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import navigator


class TitleFixtures(unittest.TestCase):
    def test_visible_emphasized_title_is_searchable(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'note.md').write_text('# The _manual_ guide\n', encoding='utf-8')
            [entry] = navigator.build_index(root)
            self.assertEqual(entry['title'], 'The manual guide')
            self.assertEqual(navigator.filter_notes([entry], 'manual guide'), [entry])
            self.assertIn('<em>manual</em>', navigator.render_markdown(
                '# The _manual_ guide', 'note.md', root))

    def test_literal_and_code_underscores_are_preserved(self):
        self.assertEqual(navigator.first_heading('# snake_case and `a_b`'), 'snake_case and a_b')
        self.assertEqual(navigator.first_heading('# `_literal_` and `*code*`'), '_literal_ and *code*')
        self.assertEqual(navigator.first_heading('# [API `_name_`](other.md)'), 'API _name_')

    def test_emphasis_uses_reader_word_and_whitespace_boundaries(self):
        for source, expected in (
            ('# _word_with_underscore_', 'word_with_underscore'),
            ('# é_manual_', 'é_manual_'),
            ('# _ manual_', '_ manual_'),
            ('# *manual* and **guide**', 'manual and guide'),
            ('# __manual__ guide', 'manual guide'),
        ):
            with self.subTest(source=source):
                self.assertEqual(navigator.first_heading(source), expected)

    def test_title_normalization_does_not_change_existing_heading_ids(self):
        rendered = navigator.render_markdown('# `x**y**z`', 'note.md', Path('.'))
        self.assertIn('id="xyz"', rendered)
        self.assertEqual(navigator.first_heading('# `x**y**z`'), 'x**y**z')
