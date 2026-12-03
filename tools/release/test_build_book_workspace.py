"""Synthetic tests for the release book's build workspace."""

from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import build_book


class BuildWorkspaceTests(unittest.TestCase):
    def setUp(self):
        files = tempfile.TemporaryDirectory(dir=Path(__file__).parent)
        self.addCleanup(files.cleanup)
        self.root = Path(files.name)
        self.shared = self.root / "graal-book-build"
        self.shared.mkdir()
        (self.shared / "other-build.txt").write_text("preserve", encoding="utf-8")

    def run_build(self, action):
        with (
            patch.object(build_book, "WORK", self.shared, create=True),
            patch.object(tempfile, "tempdir", str(self.root)),
            patch.object(build_book.sys, "argv", ["build_book.py", "--only", "04"]),
            patch.object(build_book.shutil, "which", return_value="fixture-tool"),
            patch.object(build_book, "publish_one", side_effect=action),
        ):
            build_book.main()

    def test_separate_workspaces_leave_existing_scratch_untouched(self):
        used = []

        def write_build_scratch(key):
            self.assertEqual(key, "04")
            work = build_book.WORK
            used.append(work)
            self.assertTrue(work.is_dir())
            (work / "scratch.md").write_text("generated", encoding="utf-8")

        for _ in range(2):
            self.run_build(write_build_scratch)
        self.assertTrue((self.shared / "other-build.txt").is_file())
        self.assertEqual(len(set(used)), 2)
        self.assertTrue(all(not work.exists() for work in used))

    def test_failed_build_cleans_only_its_scratch(self):
        used = []

        def fail_after_writing(key):
            work = build_book.WORK
            used.append(work)
            (work / "partial.md").write_text("partial", encoding="utf-8")
            raise SystemExit("fixture render failed")

        with self.assertRaisesRegex(SystemExit, "fixture render failed"):
            self.run_build(fail_after_writing)
        self.assertFalse(used[0].exists())
        self.assertTrue((self.shared / "other-build.txt").is_file())
