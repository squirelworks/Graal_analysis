"""Run the catalog header gate against authored TSV files, not repository data."""
import csv
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_citable_data as catalog


class CitableHeaderFixtures(unittest.TestCase):
    def check_header(self, fields, quoting, declarations=None):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'data').mkdir()
            doc = root / 'catalog.md'
            if declarations is None:
                declarations = ['`name`, `value`']
            doc.write_text(''.join(f'| `data/authored.tsv` | {columns} |\n'
                                   for columns in declarations), encoding='utf-8')
            with (root / 'data/authored.tsv').open('w', encoding='utf-8', newline='') as stream:
                if fields:
                    csv.writer(stream, delimiter='\t', quoting=quoting).writerow(fields)
            with patch.object(catalog, 'ROOT', root), patch.object(catalog, 'DOC', doc):
                catalog.test_listed_columns_match_each_header()

    def test_quoted_and_unquoted_field_names_match_the_catalog(self):
        for quoting in (csv.QUOTE_MINIMAL, csv.QUOTE_ALL):
            with self.subTest(quoting=quoting):
                self.check_header(['name', 'value'], quoting)

    def test_different_or_reordered_fields_are_still_rejected(self):
        for fields in (['value', 'name'], ['name', 'other']):
            for quoting in (csv.QUOTE_MINIMAL, csv.QUOTE_ALL):
                with self.subTest(fields=fields, quoting=quoting):
                    with self.assertRaises(AssertionError):
                        self.check_header(fields, quoting)

    def test_conflicting_declarations_are_rejected_in_either_order(self):
        correct, wrong = '`name`, `value`', '`value`, `name`'
        for declarations in ([wrong, correct], [correct, wrong]):
            with self.subTest(declarations=declarations):
                with self.assertRaisesRegex(ValueError, 'conflicting column declarations'):
                    self.check_header(['name', 'value'], csv.QUOTE_MINIMAL, declarations)

    def test_identical_repeated_declarations_keep_header_validation(self):
        declarations = ['`name`, `value`'] * 2
        self.check_header(['name', 'value'], csv.QUOTE_MINIMAL, declarations)
        with self.assertRaises(AssertionError):
            self.check_header(['value', 'name'], csv.QUOTE_MINIMAL, declarations)

    def test_missing_column_declaration_cannot_validate_an_empty_header(self):
        with self.assertRaisesRegex(ValueError, 'no column names declared'):
            self.check_header([], csv.QUOTE_MINIMAL, ['no columns'])


if __name__ == '__main__':
    unittest.main()
