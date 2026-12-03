"""Literal inline Markdown examples must not become bibliography entries."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_manual import Bibliography, footnote_text


class InlineCitationTests(unittest.TestCase):
    def test_equal_delimiter_runs_preserve_literal_citations(self):
        literals = (
            '`[bin] (example.md)`',
            '``[bin] (example.md)``',
            '```[bin] (example.md)```',
            '`` literal ` and [bin] (example.md) ``',
            '``` literal `` and [bin] (example.md) ```',
            '`` literal ``` and [bin] (example.md) ``',
        )
        for literal in literals:
            with self.subTest(literal=literal):
                bib = Bibliography()
                output = footnote_text(literal + ' Outside [doc] (actual.md)', bib)
                self.assertTrue(output.startswith(literal + ' Outside'))
                self.assertEqual(list(bib.number), ['actual.md'])
                self.assertIn('<sup class="fn">', output[len(literal):])

    def test_unclosed_or_escaped_openers_do_not_hide_prose_citations(self):
        for prose in ('Unclosed `` [doc] (actual.md)',
                      r'Escaped \` [doc] (actual.md)',
                      r'Escaped \`word` [doc] (actual.md)'):
            with self.subTest(prose=prose):
                bib = Bibliography()
                footnote_text(prose, bib)
                self.assertEqual(list(bib.number), ['actual.md'])


if __name__ == '__main__':
    unittest.main()
