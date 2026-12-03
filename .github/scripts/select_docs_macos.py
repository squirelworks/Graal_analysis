"""Classify a verified PR diff. Deferral is disabled unless explicitly enabled."""
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
import re
import subprocess

ALLOWED = frozenset({'README.md', 'INDEX.md', 'manual/README.md'})
SHA = re.compile(r'[0-9a-fA-F]{40}')
RAW = re.compile(rb':([0-7]{6}) ([0-7]{6}) ([0-9a-f]{40}) ([0-9a-f]{40}) ([A-Z][0-9]*)')

class CollectionError(Exception):
    pass

def git(repo: Path, *args: str) -> bytes:
    return subprocess.run(['git', '-C', str(repo), *args], check=True,
                          stdout=subprocess.PIPE, stderr=subprocess.DEVNULL).stdout

def parse_raw(raw: bytes) -> list[tuple[str, str, str, str]]:
    if not raw:
        return []
    if not raw.endswith(b'\0'):
        raise CollectionError('invalid-diff')
    fields = raw[:-1].split(b'\0')
    if len(fields) % 2:
        raise CollectionError('invalid-diff')
    out = []
    for index in range(0, len(fields), 2):
        match = RAW.fullmatch(fields[index])
        if not match or not fields[index + 1]:
            raise CollectionError('invalid-diff')
        old_mode, new_mode, _old, _new, status = match.groups()
        out.append((old_mode.decode(), new_mode.decode(), status.decode(),
                    fields[index + 1].decode('utf-8', errors='strict')))
    return out

def result(candidate: bool, enabled: bool, reason: str) -> dict:
    return {'docs_candidate': candidate, 'defer_macos': candidate and enabled,
            'reason': reason}

def select(repo: Path, environment: dict, enabled: bool = False) -> dict:
    if environment.get('GITHUB_EVENT_NAME') != 'pull_request':
        return result(False, enabled, 'non-pr')
    try:
        event = json.loads(Path(environment['GITHUB_EVENT_PATH']).read_text(encoding='utf-8'))
        base = event['pull_request']['base']['sha']
        head = event['pull_request']['head']['sha']
        checked = environment['GITHUB_SHA']
        if any(not isinstance(value, str) or not SHA.fullmatch(value)
               for value in (base, head, checked)):
            raise CollectionError('invalid-sha')
        if git(repo, 'rev-parse', '--is-shallow-repository').strip() != b'false':
            raise CollectionError('shallow-repository')
        if git(repo, 'rev-parse', '--verify', 'HEAD').strip().decode().lower() != checked.lower():
            raise CollectionError('checkout-mismatch')
        for value in (base, head, checked):
            if git(repo, 'cat-file', '-t', value).strip() != b'commit':
                raise CollectionError('missing-commit')
        parents = git(repo, 'show', '-s', '--format=%P', checked).decode().split()
        if [value.lower() for value in parents] != [base.lower(), head.lower()]:
            raise CollectionError('checkout-parent-mismatch')
        for value in (base, head):
            try:
                git(repo, 'merge-base', '--is-ancestor', value, checked)
            except subprocess.CalledProcessError:
                raise CollectionError('checkout-lineage-mismatch') from None
        bases = git(repo, 'merge-base', '--all', base, head).splitlines()
        if len(bases) != 1 or not SHA.fullmatch(bases[0].decode()):
            raise CollectionError('ambiguous-merge-base')
        raw = git(repo, 'diff', '--raw', '-z', '--no-renames', '--no-ext-diff',
                  '--no-textconv', '--no-abbrev', bases[0].decode(), head)
        rows = parse_raw(raw)
        if not rows:
            return result(False, enabled, 'empty-diff')
        candidate = all(old == new == '100644' and status == 'M' and path in ALLOWED
                        for old, new, status, path in rows)
        if not candidate:
            return result(False, enabled, 'non-allowlisted-change')
        return result(True, enabled, 'enabled-docs' if enabled else 'deferral-disabled')
    except CollectionError as error:
        return result(False, enabled, str(error))
    except Exception:
        # Missing metadata, Git failures and malformed records never authorize a skip.
        return result(False, enabled, 'collection-failed')

def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--enable-deferral', action='store_true',
                        help='allow deferral after a positive classification (off by default)')
    args = parser.parse_args(argv)
    selected = select(Path.cwd(), os.environ, args.enable_deferral)
    output = os.environ.get('GITHUB_OUTPUT')
    if output:
        with open(output, 'a', encoding='utf-8', newline='') as stream:
            for key in ('docs_candidate', 'defer_macos'):
                stream.write(f'{key}={str(selected[key]).lower()}\n')
    print(json.dumps(selected, sort_keys=True))
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
