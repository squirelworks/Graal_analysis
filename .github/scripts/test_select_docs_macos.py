"""Authored temporary Git histories; no repository data or network required."""
import contextlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location('docs_selector', HERE / 'select_docs_macos.py')
selector = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(selector)

class Fixture:
    def __init__(self, root, omit_readme=False):
        self.root = root.resolve()
        self.repo = self.root / 'repo'
        self.repo.mkdir()
        self.git('init', '--initial-branch=main')
        for key, value in [('user.name', 'Authored fixture'), ('user.email', 'fixture@example.invalid'),
                           ('commit.gpgsign', 'false'), ('core.autocrlf', 'false')]:
            self.git('config', key, value)
        paths = ['INDEX.md', 'manual/README.md', 'tool.py', 'data.tsv', 'data.toml',
                 'data.json', '.github/workflows/checks.yml']
        if not omit_readme:
            paths.append('README.md')
        for path in paths:
            target = self.repo / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text('authored base\n', encoding='utf-8')
        self.commit()
        self.base = self.git('rev-parse', 'HEAD').strip()

    def git(self, *args, input=None):
        process = subprocess.run(['git', '-C', str(self.repo), *args], input=input,
                                 text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                 check=True, creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
        return process.stdout

    def commit(self, add=True):
        if add:
            self.git('add', '-A')
        self.git('commit', '-m', 'authored fixture', '--allow-empty')
        return self.git('rev-parse', 'HEAD').strip()

    def change(self, path='README.md'):
        target = self.repo / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text('authored modified\n', encoding='utf-8')
        return self.commit()

    def environment(self, base=None, head=None):
        event_base = base or self.base
        actual = self.git('rev-parse', 'HEAD').strip()
        if head is None and actual == event_base:
            actual = self.commit()
        event_head = head or actual
        # Invalid-event tests still use a real ordinary checkout, then mutate metadata.
        try:
            self.git('cat-file', '-e', event_base + '^{commit}')
            self.git('cat-file', '-e', event_head + '^{commit}')
            merge_base, merge_head = event_base, event_head
        except subprocess.CalledProcessError:
            merge_base, merge_head = self.base, actual
        if merge_base == merge_head:
            merge_head = self.commit()
        tree = self.git('rev-parse', merge_head + '^{tree}').strip()
        checked = self.git('commit-tree', tree, '-p', merge_base, '-p', merge_head,
                           input='authored normal PR merge checkout').strip()
        self.git('update-ref', 'HEAD', checked)
        event = self.root / 'event.json'
        event.write_text(json.dumps({'pull_request': {'base': {'sha': event_base},
                                                     'head': {'sha': event_head}}}), encoding='utf-8')
        return {'GITHUB_EVENT_NAME': 'pull_request', 'GITHUB_EVENT_PATH': str(event),
                'GITHUB_SHA': checked}

class SelectorTests(unittest.TestCase):
    @contextlib.contextmanager
    def fixture(self, **kwargs):
        with tempfile.TemporaryDirectory(prefix='authored-git-', dir=HERE) as directory:
            root = Path(directory).resolve()
            self.assertTrue(root.is_relative_to(HERE.resolve()))
            yield Fixture(root, **kwargs)

    def assert_full(self, fixture, environment=None):
        result = selector.select(fixture.repo, environment or fixture.environment(), True)
        self.assertFalse(result['docs_candidate'])
        self.assertFalse(result['defer_macos'])
        return result

    def test_modified_allowlist_default_disabled_and_explicit_enable(self):
        with self.fixture() as fixture:
            fixture.change('README.md')
            fixture.change('INDEX.md')
            fixture.change('manual/README.md')
            environment = fixture.environment()
            self.assertEqual(selector.select(fixture.repo, environment),
                             {'docs_candidate': True, 'defer_macos': False, 'reason': 'deferral-disabled'})
            self.assertEqual(selector.select(fixture.repo, environment, True),
                             {'docs_candidate': True, 'defer_macos': True, 'reason': 'enabled-docs'})

    def test_mixed_and_nonallowlisted_changes_are_full(self):
        for path in ('tool.py', 'data.tsv', 'data.toml', 'data.json',
                     '.github/workflows/checks.yml', 'manual/chapter.md'):
            with self.subTest(path=path), self.fixture() as fixture:
                fixture.change('README.md')
                fixture.change(path)
                self.assert_full(fixture)

    def test_added_deleted_renamed_mode_and_type_changes_are_full(self):
        for action in ('added', 'deleted', 'renamed', 'mode', 'type'):
            with self.subTest(action=action), self.fixture(omit_readme=action == 'added') as fixture:
                if action == 'added':
                    fixture.change('README.md')
                elif action == 'deleted':
                    (fixture.repo / 'README.md').unlink()
                    fixture.commit()
                elif action == 'renamed':
                    fixture.git('mv', 'README.md', 'renamed.md')
                    fixture.commit()
                elif action == 'mode':
                    fixture.git('update-index', '--chmod=+x', 'README.md')
                    fixture.commit(add=False)
                else:
                    blob = fixture.git('hash-object', '-w', '--stdin', input='authored-target').strip()
                    fixture.git('update-index', '--cacheinfo', '120000,' + blob + ',README.md')
                    fixture.commit(add=False)
                self.assert_full(fixture)

    def test_empty_diff_non_pr_and_bad_metadata_fail_full(self):
        with self.fixture() as fixture:
            self.assertEqual(self.assert_full(fixture)['reason'], 'empty-diff')
            fixture.change()
            env = fixture.environment()
            for changes in ({'GITHUB_EVENT_NAME': 'push'}, {'GITHUB_SHA': 'short'},
                            {'GITHUB_SHA': '0' * 40}, {'GITHUB_EVENT_PATH': str(fixture.root / 'absent')}):
                with self.subTest(changes=changes):
                    self.assert_full(fixture, dict(env, **changes))
            path = Path(env['GITHUB_EVENT_PATH'])
            for text in ('not JSON', '[]', '{}'):
                with self.subTest(event=text):
                    path.write_text(text, encoding='utf-8')
                    self.assert_full(fixture, env)

    def test_missing_commit_checkout_mismatch_and_shallow_are_full(self):
        with self.fixture() as fixture:
            fixture.change()
            environment = fixture.environment(head='f' * 40)
            self.assert_full(fixture, environment)
            environment = fixture.environment()
            environment['GITHUB_SHA'] = fixture.base
            self.assertEqual(self.assert_full(fixture, environment)['reason'], 'checkout-mismatch')
            environment = fixture.environment()
            (fixture.repo / '.git/shallow').write_text(fixture.base + '\n', encoding='ascii')
            self.assertEqual(self.assert_full(fixture, environment)['reason'], 'shallow-repository')

    def test_unique_merge_base_and_unrelated_histories_fail_full(self):
        with self.fixture() as fixture:
            root_tree = fixture.git('rev-parse', fixture.base + '^{tree}').strip()
            a = fixture.git('commit-tree', root_tree, '-p', fixture.base, input='authored A').strip()
            b = fixture.git('commit-tree', root_tree, '-p', fixture.base, input='authored B').strip()
            c = fixture.git('commit-tree', root_tree, '-p', a, '-p', b, input='authored C').strip()
            d = fixture.git('commit-tree', root_tree, '-p', b, '-p', a, input='authored D').strip()
            combined = fixture.git('commit-tree', root_tree, '-p', c, '-p', d, input='authored combined checkout').strip()
            fixture.git('update-ref', 'HEAD', combined)
            self.assertEqual(self.assert_full(fixture, fixture.environment(base=c, head=d))['reason'],
                             'ambiguous-merge-base')
            other = fixture.git('commit-tree', root_tree, input='authored unrelated root').strip()
            self.assert_full(fixture, fixture.environment(head=other))

    def test_extra_code_descendant_checkout_is_rejected(self):
        with self.fixture() as fixture:
            head = fixture.change()
            environment = fixture.environment(head=head)
            fixture.change('tool.py')
            checked = fixture.git('rev-parse', 'HEAD').strip()
            environment['GITHUB_SHA'] = checked
            # Old ancestor-only binding admitted this graph: both event commits
            # remain ancestors and their original diff changes only README.md.
            fixture.git('merge-base', '--is-ancestor', fixture.base, checked)
            fixture.git('merge-base', '--is-ancestor', head, checked)
            self.assertEqual(fixture.git('diff', '--name-only', fixture.base, head).strip(), 'README.md')
            self.assertEqual(self.assert_full(fixture, environment)['reason'],
                             'checkout-parent-mismatch')

    def test_incorrect_merge_parent_forms_are_full(self):
        for form in ('single', 'none', 'reversed', 'wrong', 'octopus'):
            with self.subTest(form=form), self.fixture() as fixture:
                head = fixture.change()
                environment = fixture.environment(head=head)
                tree = fixture.git('rev-parse', head + '^{tree}').strip()
                side = fixture.git('commit-tree', tree, '-p', fixture.base,
                                   input='authored distinct side commit').strip()
                parents = {'single': [head], 'none': [], 'reversed': [head, fixture.base],
                           'wrong': [fixture.base, side], 'octopus': [fixture.base, head, side]}[form]
                arguments = ['commit-tree', tree]
                for parent in parents:
                    arguments += ['-p', parent]
                checked = fixture.git(*arguments, input='authored wrong checkout').strip()
                fixture.git('update-ref', 'HEAD', checked)
                environment['GITHUB_SHA'] = checked
                self.assertEqual(self.assert_full(fixture, environment)['reason'],
                                 'checkout-parent-mismatch')

    def test_raw_parser_requires_complete_records(self):
        sha = b'1' * 40
        valid = b':100644 100644 ' + sha + b' ' + sha + b' M\0README.md\0'
        self.assertEqual(selector.parse_raw(valid), [('100644', '100644', 'M', 'README.md')])
        for raw in (valid[:-1], b'bad\0README.md\0', valid + b'orphan\0',
                    b':100644 100644 ' + sha + b' ' + sha + b' M\0\0'):
            with self.subTest(raw=raw), self.assertRaises((selector.CollectionError, UnicodeDecodeError)):
                selector.parse_raw(raw)

    def test_cli_wires_static_json_and_github_outputs_without_enable(self):
        with self.fixture() as fixture:
            fixture.change()
            output = fixture.root / 'output'
            environment = os.environ.copy()
            environment.update(fixture.environment(), GITHUB_OUTPUT=str(output))
            process = subprocess.run([sys.executable, '-B', str(HERE / 'select_docs_macos.py')],
                                     cwd=fixture.repo, env=environment, check=True, text=True,
                                     stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                     creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
            self.assertEqual(json.loads(process.stdout),
                             {'docs_candidate': True, 'defer_macos': False, 'reason': 'deferral-disabled'})
            self.assertEqual(output.read_text(encoding='utf-8'),
                             'docs_candidate=true\ndefer_macos=false\n')
            self.assertEqual(process.stderr, '')
            output.unlink()
            process = subprocess.run([sys.executable, '-B', str(HERE / 'select_docs_macos.py'),
                                      '--enable-deferral'], cwd=fixture.repo, env=environment,
                                     check=True, text=True, stdout=subprocess.PIPE,
                                     stderr=subprocess.PIPE,
                                     creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
            self.assertEqual(json.loads(process.stdout),
                             {'docs_candidate': True, 'defer_macos': True, 'reason': 'enabled-docs'})
            self.assertEqual(output.read_text(encoding='utf-8'),
                             'docs_candidate=true\ndefer_macos=true\n')

    def test_cli_collection_failure_returns_zero_and_explicit_full_outputs(self):
        with self.fixture() as fixture:
            fixture.change()
            output = fixture.root / 'output'
            environment = os.environ.copy()
            environment.update(fixture.environment(), GITHUB_OUTPUT=str(output), GITHUB_SHA='invalid')
            process = subprocess.run([sys.executable, '-B', str(HERE / 'select_docs_macos.py'),
                                      '--enable-deferral'], cwd=fixture.repo, env=environment,
                                     check=True, text=True, stdout=subprocess.PIPE,
                                     stderr=subprocess.PIPE,
                                     creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
            self.assertEqual(json.loads(process.stdout),
                             {'docs_candidate': False, 'defer_macos': False, 'reason': 'invalid-sha'})
            self.assertEqual(output.read_text(encoding='utf-8'),
                             'docs_candidate=false\ndefer_macos=false\n')
            self.assertEqual(process.stderr, '')

if __name__ == '__main__':
    unittest.main()
