"""Authored label fixtures only; no corpus or listener."""
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import navigator

class NavigatorLabelFixtures(unittest.TestCase):
    def test_escaped_label_punctuation_and_backslash_parity(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'b.md').write_text('# Target\n', encoding='utf-8')
            cases = ((r'[A\] B](b.md)', 'A] B'),
                     (r'[A\\](b.md)', 'A\\'),
                     (r'[A\\\] B](b.md)', 'A\\] B'),
                     (r'[A\[ B](b.md)', 'A[ B'),
                     (r'[**A\] B**](b.md)', '<strong>A] B</strong>'),
                     ('[A B](b.md)', 'A B'))
            for source, visible in cases:
                with self.subTest(source=source):
                    rendered = navigator.render_markdown(source, 'a.md', root)
                    self.assertIn('data-note="b.md">' + visible + '</a>', rendered)
                    self.assertEqual(navigator.outgoing_links(source, 'a.md', root), ['b.md'])

    def test_query_and_fragment_destinations_are_unchanged(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'b.md').write_text('# Target\n', encoding='utf-8')
            source = r'[A\] B](b.md?plain=1#section)'
            rendered = navigator.render_markdown(source, 'a.md', root)
            self.assertIn('href="/note?path=b.md#section"', rendered)
            self.assertIn('data-note="b.md">A] B</a>', rendered)
            self.assertEqual(navigator.outgoing_links(source, 'a.md', root), ['b.md'])

    def test_link_label_does_not_cross_a_literal_line_break(self):
        self.assertIsNone(navigator._match_link('[A\\\nB](b.md)', 0))

    def test_ordinary_paragraph_escaping_is_unchanged(self):
        self.assertEqual(navigator.render_markdown(r'A\] B', 'a.md', Path('.')),
                         '<p>A\\] B</p>')

if __name__ == '__main__':
    unittest.main()
