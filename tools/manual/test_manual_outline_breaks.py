"""Authored navigation labels and hierarchy, without PDF dependencies."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_manual import outline_entries


class OutlineBreakTests(unittest.TestCase):
    def test_line_breaks_preserve_labels_and_part_hierarchy(self):
        for separator in ('<br>', '<br/>', '<br />'):
            with self.subTest(separator=separator):
                html = (f'<h1 id="part">2{separator}Wire protocol</h1>'
                        '<h1 id="chapter">2.1 Framing</h1>'
                        f'<h2 id="section">Header{separator}fields</h2>')
                self.assertEqual(outline_entries(html), [
                    (0, 'part', '2 Wire protocol'),
                    (1, 'chapter', '2.1 Framing'),
                    (2, 'section', 'Header fields'),
                ])

    def test_inline_formatting_entities_and_outside_breaks_are_unchanged(self):
        html = ('<br><h1 id="part">2 Wire <em>protocol</em></h1><br>'
                '<h1 id="chapter">2.1 Framing &amp; encoding</h1>'
                '<h2 id="section">Header fields</h2><br>')
        self.assertEqual(outline_entries(html), [
            (0, 'part', '2 Wire protocol'),
            (1, 'chapter', '2.1 Framing & encoding'),
            (2, 'section', 'Header fields'),
        ])


if __name__ == '__main__':
    unittest.main()
