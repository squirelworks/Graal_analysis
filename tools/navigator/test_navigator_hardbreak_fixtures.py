"""Authored explicit-break fixtures; no corpus or listener."""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import navigator


class HardBreakFixtures(unittest.TestCase):
    def render(self, text):
        return navigator.render_markdown(text, 'authored.md', Path('.'))

    def test_explicit_breaks_survive_paragraph_assembly(self):
        for marker in ('  ', '\\'):
            with self.subTest(marker=marker):
                self.assertEqual(self.render('First' + marker + '\nSecond'),
                                 '<p>First<br>\nSecond</p>')

    def test_soft_wrapping_and_final_lines_do_not_gain_breaks(self):
        self.assertEqual(self.render('First\nSecond'), '<p>First Second</p>')
        self.assertEqual(self.render('First \nSecond'), '<p>First Second</p>')
        self.assertEqual(self.render('First  \n'), '<p>First</p>')
        self.assertEqual(self.render('First\\\n'), '<p>First\\</p>')

    def test_literal_code_and_list_items_keep_existing_behavior(self):
        self.assertEqual(self.render('`First  \nSecond`'), '<p><code>First Second</code></p>')
        self.assertEqual(self.render('`First\\\nSecond`'), '<p><code>First\\ Second</code></p>')
        self.assertEqual(self.render('```\nFirst  \nSecond\n```'),
                         '<pre><code>First  \nSecond</code></pre>')
        self.assertEqual(self.render('- First  \n- Second'), '<ul><li>First  </li><li>Second</li></ul>')

    def test_paired_backslashes_remain_literal_without_a_break(self):
        self.assertEqual(self.render('First\\\\\nSecond'), '<p>First\\\\ Second</p>')
        self.assertEqual(self.render('First\\\\\\\nSecond'), '<p>First\\\\<br>\nSecond</p>')

    def test_soft_wrapped_links_keep_existing_navigation(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'b.md').write_text('# B\n', encoding='utf-8')
            for source in ('[First\nSecond](b.md)', '[Target](b.md\n)'):
                with self.subTest(source=source):
                    rendered = navigator.render_markdown(source, 'a.md', root)
                    self.assertIn('data-note="b.md"', rendered)
                    self.assertEqual(navigator.outgoing_links(source, 'a.md', root), ['b.md'])
