"""Authored numbered-list display controls; no corpus or listener."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import navigator


class OrderedListFixtures(unittest.TestCase):
    def render(self, text):
        return navigator.render_markdown(text, 'authored.md', Path('.'))

    def test_nondefault_first_marker_is_preserved(self):
        for first in (0, 3, 12):
            with self.subTest(first=first):
                self.assertEqual(self.render(f'{first}. First\n99. Next'),
                                 f'<ol start="{first}"><li>First</li><li>Next</li></ol>')

    def test_nested_and_separate_lists_keep_their_own_start(self):
        self.assertEqual(self.render('3. Parent\n  5. Child\n  6. Next'),
                         '<ol start="3"><li>Parent<ol start="5">'
                         '<li>Child</li><li>Next</li></ol></li></ol>')
        self.assertEqual(self.render('3. First\n\nA paragraph.\n\n7. Later'),
                         '<ol start="3"><li>First</li></ol>\n<p>A paragraph.</p>\n'
                         '<ol start="7"><li>Later</li></ol>')

    def test_default_and_unordered_list_output_is_unchanged(self):
        self.assertEqual(self.render('1. First\n2. Next'),
                         '<ol><li>First</li><li>Next</li></ol>')
        self.assertEqual(self.render('- First\n- Next'),
                         '<ul><li>First</li><li>Next</li></ul>')
