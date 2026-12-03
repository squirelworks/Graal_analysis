"""Tests for tools/manual/coverage.py. Standard library + pytest."""

from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(HERE))

import coverage  # noqa: E402

HEADER = 'path\tstatus\tsections\tplanned\treason\n'
NOTE = ''.join(f'`term{i:02d}` ' for i in range(10))


def make_repo(tmp_path: Path, manual: str, row: str, explained: str | None = None) -> Path:
    (tmp_path / 'manual').mkdir()
    (tmp_path / 'manual' / '01-builds.md').write_text(manual, encoding='utf-8')
    (tmp_path / 'notes').mkdir()
    (tmp_path / 'notes' / 'a.md').write_text(NOTE, encoding='utf-8')
    (tmp_path / 'manual' / 'sources.tsv').write_text(HEADER + row + '\n', encoding='utf-8')
    if explained is not None:
        (tmp_path / 'manual' / 'coverage-explained.tsv').write_text(
            'path\tterm\treason\n' + explained, encoding='utf-8')
    return tmp_path


def test_lists_every_miss_and_part(tmp_path):
    root = make_repo(tmp_path, 'term00 term01', 'notes/a.md\tcited\t4.2; E\t\t')
    [rec] = coverage.run(root)
    assert rec['part'] == 'IV'
    assert rec['terms'] == 10
    assert len(rec['missing']) == 8
    assert rec['unexplained'] == rec['missing']


def test_explained_terms_and_wildcard(tmp_path):
    root = make_repo(tmp_path, '', 'notes/a.md\tcited\t2\t\t',
                     'notes/a.md\tterm00\tbookkeeping\n')
    [rec] = coverage.run(root)
    assert 'term00' in rec['missing'] and 'term00' not in rec['unexplained']
    (root / 'manual' / 'coverage-explained.tsv').write_text(
        'path\tterm\treason\nnotes/a.md\t*\tout of scope\n', encoding='utf-8')
    assert coverage.run(root)[0]['unexplained'] == []


def test_strict_exit(tmp_path, capsys):
    root = make_repo(tmp_path, '', 'notes/a.md\tcited\tE\t\t')
    assert coverage.main(['--root', str(root)]) == 0
    assert coverage.main(['--root', str(root), '--strict']) == 1
    full = ' '.join(f'term{i:02d}' for i in range(10))
    (root / 'manual' / '01-builds.md').write_text(full, encoding='utf-8')
    assert coverage.main(['--root', str(root), '--strict']) == 0


def test_excluded_rows_are_not_measured(tmp_path):
    root = make_repo(tmp_path, '', 'notes/a.md\texcluded\t\t\tnot Graal')
    assert coverage.run(root) == []


def test_runs_on_repo():
    assert coverage.run(REPO)


def test_protocol_prefixes_are_reported_as_missing(tmp_path):
    names = [f'PLO_SAMPLE{i:02d}' for i in range(10)]
    root = make_repo(tmp_path, ' '.join(name + '_DETAIL' for name in names),
                     'notes/a.md\tcited\t1\t1\t')
    (root / 'notes/a.md').write_text(' '.join(f'`{name}`' for name in names), encoding='utf-8')
    [record] = coverage.run(root)
    assert record['terms'] == 10
    assert record['missing'] == sorted(names)
    assert record['unexplained'] == sorted(names)
    (root / 'manual/01-builds.md').write_text(' '.join(f'(`{name.lower()}`),' for name in names), encoding='utf-8')
    [record] = coverage.run(root)
    assert record['missing'] == record['unexplained'] == []


def test_appendix_citations_share_the_parent_report_group(tmp_path, capsys):
    root = make_repo(tmp_path, '', 'notes/a.md\tcited\tE.2\t\t')
    for name in ('b', 'c'):
        (root / f'notes/{name}.md').write_text(NOTE, encoding='utf-8')
    with (root / 'manual' / 'sources.tsv').open('a', encoding='utf-8') as fh:
        fh.write('notes/b.md\tcited\tE#13; A\t\t\n')
        fh.write('notes/c.md\tcited\tF.1; 4.2\t\t\n')

    assert [r['part'] for r in coverage.run(root)] == ['App. E', 'App. E', 'IV']
    assert coverage.main(['--root', str(root)]) == 0
    app_rows = [line.split() for line in capsys.readouterr().out.splitlines()
                if line.startswith('App.')]
    assert app_rows == [['App.', 'E', '2', '20', '20', '20', '0%']]


def test_contributor_readme_does_not_count_as_manual_coverage(tmp_path):
    full = ' '.join(f'term{i:02d}' for i in range(10))
    root = make_repo(tmp_path, 'term00', 'notes/a.md\tcited\t1\t1\t')
    (root / 'manual' / 'README.md').write_text(full, encoding='utf-8')
    [record] = coverage.run(root)
    assert record['missing'] == [f'term{i:02d}' for i in range(1, 10)]
    assert coverage.main(['--root', str(root), '--strict']) == 1


def test_unlisted_markdown_cannot_satisfy_strict_coverage(tmp_path):
    root = make_repo(tmp_path, 'term00', 'notes/a.md\tcited\t1\t1\t')
    full = ' '.join(f'term{i:02d}' for i in range(10))
    for name in ('extra.md', '02-protocol/nested/deep.md',
                 'unconfigured/note.md', 'appendices/app-extra.md'):
        path = root / 'manual' / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(full, encoding='utf-8')
    assert len(coverage.run(root)[0]['missing']) == 9
    assert coverage.main(['--root', str(root), '--strict']) == 1


def test_direct_group_readme_is_a_published_input(tmp_path):
    root = make_repo(tmp_path, 'term00', 'notes/a.md\tcited\t1\t1\t')
    group = root / 'manual/02-protocol'
    group.mkdir()
    (group / 'README.md').write_text(' '.join(f'term{i:02d}' for i in range(10)), encoding='utf-8')
    assert coverage.run(root)[0]['missing'] == []


def test_current_repository_report_inputs_equal_builder_inputs():
    import build_manual
    assert coverage.check_carry.manual_files(REPO) == build_manual.chapter_files(REPO / 'manual')
