"""Authored publication lifecycle controls; no renderer or source corpus."""

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_manual


class OutputPublicationTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.out = self.root / 'edition.pdf'
        self.targets = []

    def invoke(self, mode):
        def html(_markdown, work, *_args):
            path = work / 'authored.html'
            path.write_text('<h1>Authored</h1>', encoding='utf-8')
            return path

        def render(_html, target, _chromium):
            self.targets.append(target)
            target.write_bytes(b'new publication')
            if mode == 'render-failure':
                raise OSError('authored interrupted render')
            return [('overflow', 'Authored table', 1200)] if mode == 'overflow' else []

        def outline(*_args):
            if mode == 'outline-failure':
                raise RuntimeError('authored outline failure')
            return 1

        def print_set(target, _chromium):
            if mode in ('print-set-failure', 'with-inserts'):
                target.with_name(target.stem + '-a3-inserts.pdf').write_bytes(b'new inserts')
                if mode == 'print-set-failure':
                    raise OSError('authored print-set failure')
                target.with_name(target.stem + '-print-a4.pdf').write_bytes(b'new print copy')
                return [(1, 'Authored')]
            return []

        replacements = {
            'commit_of': lambda _root: 'authored',
            'chapter_files': lambda _manual: [],
            'join_chapters': lambda _files: 'Authored',
            'move_sources': lambda text, _bib: text,
            'find_pandoc': lambda: 'authored-pandoc',
            'build_html': html,
            'print_pdf': render,
            'add_outline': outline,
            'scrub_browser_version': lambda data: data + b'-scrubbed',
            'page_count': lambda _data: 1,
            'write_print_set': print_set,
        }
        with contextlib.ExitStack() as stack:
            for name, replacement in replacements.items():
                stack.enter_context(patch.object(build_manual, name, replacement))
            stack.enter_context(contextlib.redirect_stdout(io.StringIO()))
            stack.enter_context(contextlib.redirect_stderr(io.StringIO()))
            return build_manual.main(['--root', str(self.root), '--out', str(self.out)])

    def assert_staging_clean(self):
        self.assertEqual(list(self.root.glob('.graal-trm-*')), [])

    def test_render_and_postprocessing_failures_preserve_prior_pdf(self):
        for mode, error in (('render-failure', OSError), ('outline-failure', RuntimeError)):
            with self.subTest(mode=mode):
                self.out.write_bytes(b'old publication')
                with self.assertRaises(error):
                    self.invoke(mode)
                self.assertEqual(self.out.read_bytes(), b'old publication')
                self.assert_staging_clean()

    def test_validation_failure_preserves_prior_pdf_and_nonzero_status(self):
        self.out.write_bytes(b'old publication')
        self.assertEqual(self.invoke('overflow'), 1)
        self.assertEqual(self.out.read_bytes(), b'old publication')
        self.assert_staging_clean()

    def test_print_set_failure_keeps_prior_main_and_sidecar(self):
        self.out.write_bytes(b'old publication')
        sidecar = self.root / 'edition-a3-inserts.pdf'
        sidecar.write_bytes(b'old inserts')
        with self.assertRaises(OSError):
            self.invoke('print-set-failure')
        self.assertEqual(self.out.read_bytes(), b'old publication')
        self.assertEqual(sidecar.read_bytes(), b'old inserts')
        self.assert_staging_clean()

    def test_failed_new_output_remains_absent(self):
        with self.assertRaises(OSError):
            self.invoke('render-failure')
        self.assertFalse(self.out.exists())
        self.assertEqual(self.invoke('overflow'), 1)
        self.assertFalse(self.out.exists())
        self.assert_staging_clean()

    def test_success_promotes_same_named_staged_main_and_print_files(self):
        for existing in (False, True):
            with self.subTest(existing=existing):
                self.out.unlink(missing_ok=True)
                if existing:
                    self.out.write_bytes(b'old publication')
                self.assertEqual(self.invoke('with-inserts'), 0)
                self.assertEqual(self.out.read_bytes(), b'new publication-scrubbed')
                self.assertEqual((self.root / 'edition-a3-inserts.pdf').read_bytes(), b'new inserts')
                self.assertEqual((self.root / 'edition-print-a4.pdf').read_bytes(), b'new print copy')
                staged = self.targets[-1]
                self.assertEqual(staged.name, self.out.name)
                self.assertEqual(staged.parent.parent, self.out.parent)
                self.assertNotEqual(staged, self.out)
                self.assert_staging_clean()

    def test_failed_main_promotion_preserves_prior_pdf(self):
        self.out.write_bytes(b'old publication')
        original = Path.replace

        def replace(source, target):
            if Path(target) == self.out:
                raise OSError('authored replacement failure')
            return original(source, target)

        with patch.object(Path, 'replace', replace), self.assertRaises(OSError):
            self.invoke('success')
        self.assertEqual(self.out.read_bytes(), b'old publication')
        self.assert_staging_clean()

    def test_print_set_promotion_is_separate_from_main_replacement(self):
        self.out.write_bytes(b'old publication')
        (self.root / 'edition-a3-inserts.pdf').write_bytes(b'old inserts')
        original = Path.replace

        def replace(source, target):
            if Path(target) == self.out:
                raise OSError('authored main replacement failure')
            return original(source, target)

        with patch.object(Path, 'replace', replace), self.assertRaises(OSError):
            self.invoke('with-inserts')
        self.assertEqual(self.out.read_bytes(), b'old publication')
        self.assertEqual((self.root / 'edition-a3-inserts.pdf').read_bytes(), b'new inserts')
        self.assertEqual((self.root / 'edition-print-a4.pdf').read_bytes(), b'new print copy')
        self.assert_staging_clean()
