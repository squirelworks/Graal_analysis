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
    def check_header(self, fields, quoting):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'data').mkdir()
            doc = root / 'catalog.md'
            doc.write_text('| `data/authored.tsv` | `name`, `value` |\n', encoding='utf-8')
            with (root / 'data/authored.tsv').open('w', encoding='utf-8', newline='') as stream:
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


if __name__ == '__main__':
    unittest.main()
