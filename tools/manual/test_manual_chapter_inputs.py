"""Authored input completeness controls; no manual corpus or PDF tools."""
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_manual


def populate(root):
    expected = []
    for entry in build_manual.ORDER:
        if isinstance(entry, tuple):
            folder = root / entry[0]
            folder.mkdir()
            for name in ('z.md', 'a.md'):
                (folder / name).write_text('# Authored\n', encoding='utf-8')
            expected.extend([folder / 'a.md', folder / 'z.md'])
        else:
            path = root / entry
            path.write_text('# Authored\n', encoding='utf-8')
            expected.append(path)
    return expected


class ChapterInputTests(unittest.TestCase):
    def test_complete_tree_keeps_configured_and_filename_order(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            expected = populate(root)
            for name in ('app-z.md', 'app-a.md'):
                (root / name).write_text('# Appendix\n', encoding='utf-8')
            expected.extend([root / 'app-a.md', root / 'app-z.md'])
            self.assertEqual(build_manual.chapter_files(root), expected)

    def test_individual_missing_chapter_still_reports_its_path(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            populate(root)
            (root / '01-builds.md').unlink()
            with self.assertRaisesRegex(SystemExit, '01-builds.md'):
                build_manual.chapter_files(root)

    def test_missing_or_empty_configured_groups_are_rejected(self):
        for group in (e[0] for e in build_manual.ORDER if isinstance(e, tuple)):
            for remove_directory in (False, True):
                with self.subTest(group=group, missing=remove_directory):
                    with tempfile.TemporaryDirectory() as directory:
                        root = Path(directory)
                        populate(root)
                        for path in (root / group).glob('*.md'):
                            path.unlink()
                        if remove_directory:
                            (root / group).rmdir()
                        with self.assertRaisesRegex(SystemExit, group):
                            build_manual.chapter_files(root)


if __name__ == '__main__':
    unittest.main()
