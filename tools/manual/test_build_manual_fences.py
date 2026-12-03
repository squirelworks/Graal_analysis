"""Authored fenced-literal controls; no PDF tools or repository corpus needed."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_manual import Bibliography, move_sources


class FencedSourcesTests(unittest.TestCase):
    def assert_preserved(self, block):
        bib = Bibliography()
        result = move_sources(block + '\nOutside [doc] (actual.md).\n', bib)
        self.assertTrue(result.startswith(block + '\n'))
        self.assertEqual(list(bib.number), ['actual.md'])
        self.assertIn('<sup class="fn">', result[len(block):])

    def test_both_delimiters_preserve_literal_citations_and_tables(self):
        for fence in ('```', '~~~', '````', '~~~~'):
            with self.subTest(fence=fence):
                self.assert_preserved(
                    fence + 'text\nLiteral [bin] (example.md)\n'
                    '| Rule | Source |\n| --- | --- |\n'
                    '| literal | [doc] (table.md) |\n' + fence)

    def test_shorter_or_different_fences_do_not_close_the_block(self):
        for opener, false_close in (('````', '```'), ('~~~~', '~~~'),
                                    ('```', '~~~'), ('~~~', '```'),
                                    ('```', '``` trailing')):
            with self.subTest(opener=opener, false_close=false_close):
                self.assert_preserved(opener + '\n' + false_close +
                                      '\nLiteral [bin] (example.md)\n' + opener)

    def test_longer_indented_closer_ends_the_block(self):
        self.assert_preserved('  ~~~text\nLiteral [bin] (example.md)\n   ~~~~~  ')

    def test_unclosed_fence_preserves_the_remaining_literal_text(self):
        block = '~~~text\nLiteral [bin] (example.md)\n'
        bib = Bibliography()
        self.assertEqual(move_sources(block, bib), block)
        self.assertEqual(bib.number, {})


if __name__ == '__main__':
    unittest.main()
