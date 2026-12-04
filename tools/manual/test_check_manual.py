"""Tests for tools/manual/check_manual.py. Standard library + pytest."""

from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(HERE))

import check_manual  # noqa: E402

HEADER = 'path\tstatus\tsections\tplanned\treason\n'


def make_repo(tmp_path: Path, files: dict[str, str], sources: str | None = None) -> Path:
    for rel, text in files.items():
        path = tmp_path / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')
    if sources is None:
        notes = check_manual.walk_notes(tmp_path)
        sources = HEADER + ''.join(f'{n}\tpending\t\t\t\n' for n in notes)
    (tmp_path / 'manual').mkdir(exist_ok=True)
    (tmp_path / 'manual' / 'sources.tsv').write_text(sources, encoding='utf-8')
    return tmp_path


def errors(root: Path, final: bool = False) -> list[str]:
    return check_manual.run(root, final=final).errors


REF = '<!-- manual: kind=reference status=draft -->\n'
STUB = '<!-- manual: kind=reference status=stub -->\n'


def test_real_manual_passes():
    assert errors(REPO) == []


def test_untagged_fact_fails(tmp_path):
    root = make_repo(tmp_path, {
        'protocol/a.md': '# A\n',
        'manual/01-x.md': REF + '# 1 X\n\nThe frame length is big-endian.\n',
    })
    errs = errors(root)
    assert any('no `[tag] (path)` source' in e for e in errs)


def test_tagged_fact_and_table_pass(tmp_path):
    root = make_repo(tmp_path, {
        'protocol/a.md': '# A\n\n## Frame\n',
        'manual/01-x.md': REF + (
            '# 1 X\n\nThe frame length is big-endian [srv][2.05] (protocol/a.md#frame).\n\n'
            '| Field | Source |\n| --- | --- |\n| length | [cap] (protocol/a.md) |\n'
        ),
    }, sources=HEADER + 'protocol/a.md\tcited\t1\t\t\n')
    assert errors(root) == []


def test_untagged_table_row_fails(tmp_path):
    root = make_repo(tmp_path, {
        'protocol/a.md': '# A\n',
        'manual/01-x.md': REF + '# 1 X\n\n| Field | Source |\n| --- | --- |\n| length | none |\n',
    })
    assert any(':6: factual line' in e for e in errors(root))


def test_missing_cited_path_fails(tmp_path):
    root = make_repo(tmp_path, {
        'manual/01-x.md': REF + '# 1 X\n\nA fact [bin] (protocol/missing.md).\n',
    })
    assert any('does not exist' in e for e in errors(root))


def test_citing_note_must_list_section(tmp_path):
    root = make_repo(tmp_path, {
        'protocol/a.md': '# A\n',
        'manual/01-x.md': REF + '# 1 X\n\nA fact [bin] (protocol/a.md).\n',
    })
    assert any('not listed in its sections column' in e for e in errors(root))


def test_note_without_row_fails(tmp_path):
    root = make_repo(tmp_path, {'protocol/a.md': '# A\n', 'manual/01-x.md': STUB + '# 1 X\n'},
                     sources=HEADER)
    assert any('protocol/a.md has no row' in e for e in errors(root))


def test_pending_fails_only_in_final(tmp_path):
    root = make_repo(tmp_path, {'protocol/a.md': '# A\n', 'manual/01-x.md': STUB + '# 1 X\n'})
    assert errors(root) == []
    assert any('still pending' in e for e in errors(root, final=True))


def test_excluded_needs_reason_and_cited_needs_sections(tmp_path):
    root = make_repo(tmp_path, {
        'protocol/a.md': '# A\n', 'protocol/b.md': '# B\n', 'manual/01-x.md': STUB + '# 1 X\n',
    }, sources=HEADER + 'protocol/a.md\texcluded\t\t\t\nprotocol/b.md\tcited\t\t\t\n')
    errs = errors(root)
    assert any('needs a reason' in e for e in errs)
    assert any('needs the sections' in e for e in errs)


def test_unresolved_cross_reference_fails(tmp_path):
    root = make_repo(tmp_path, {
        'manual/01-x.md': REF + '# 1 X\n\n## 1.1 Y\n\n→ §1.1 and → §1.2\n\nSee → App. E#3.\n',
        'manual/app-e.md': STUB + '# Appendix E. Open\n\n### E#1 One\n',
    })
    errs = errors(root)
    assert any('§1.2 does not resolve' in e for e in errs)
    assert not any('§1.1 does not' in e for e in errs)
    assert any('App. E#3 does not resolve' in e for e in errs)


def test_stub_rejects_content(tmp_path):
    root = make_repo(tmp_path, {
        'manual/01-x.md': STUB + '# 1 X\n\n> Status: stub.\n\nSome text [bin] (manual/01-x.md).\n',
    })
    assert any('stub file has content' in e for e in errors(root))


def test_missing_header_fails(tmp_path):
    root = make_repo(tmp_path, {'manual/01-x.md': '# 1 X\n'})
    assert any('missing `<!-- manual' in e for e in errors(root))


def test_leak_patterns(tmp_path):
    lines = [
        'FUN_' + '0040' + '1000',
        '0x' + '0040' + '1a2b',
        'loc' + 'alhost',
        'host 10.' + '1.2.3',
        'graal' + 'online.com',
    ]
    body = '\n\n'.join(f'{line} [bin] (manual/01-x.md)' for line in lines)
    root = make_repo(tmp_path, {'manual/01-x.md': REF + '# 1 X\n\n' + body + '\n'})
    errs = [e for e in errors(root) if 'leak' in e]
    assert len(errs) >= len(lines)


def test_version_string_is_not_an_ip(tmp_path):
    root = make_repo(tmp_path, {
        'manual/01-x.md': REF + '# 1 X\n\nFileVersion 2.2.2.0 [bin] (manual/01-x.md).\n',
    })
    assert not any('dotted IP' in e for e in errors(root))


def test_message_index_completeness(tmp_path):
    ids = '| Id | Wire | Name |\n|---:|:---:|---|\n| 0 | 0x20 | `PLO_LEVELBOARD` |\n| 1 | 0x21 | `PLI_LEVELWARP` |\n'
    root = make_repo(tmp_path, {
        'protocol/packet-ids.md': '# Ids\n\n' + ids,
        'manual/app-a.md': ('<!-- manual: kind=reference status=draft -->\n# Appendix A. Messages\n\n'
                            '| Name | Section | Source |\n| --- | --- | --- |\n'
                            '| PLO_LEVELBOARD | → §1 | [srv] (protocol/packet-ids.md) |\n'),
    }, sources=HEADER + 'protocol/packet-ids.md\tpending\tA\t\t\n')
    errs = errors(root)
    assert any('PLI_LEVELWARP' in e for e in errs)
    assert not any('PLO_LEVELBOARD from' in e for e in errs)


def test_prop_index_completeness(tmp_path):
    props = ('# Props\n\n## PLPROP (player)\n\n| Id | Name |\n|---|---|\n| 0 | NICKNAME |\n| 1 | MAXPOWER |\n\n'
             '## BDPROP (baddy)\n\n| Id | Name |\n|---|---|\n| 2 | MODE |\n')
    root = make_repo(tmp_path, {
        'protocol/player-props.md': props,
        'manual/app-b.md': ('<!-- manual: kind=reference status=draft -->\n# Appendix B. Props\n\n'
                            '| Kind | Id | Source |\n| --- | --- | --- |\n'
                            '| PLPROP | 0 | [srv] (protocol/player-props.md) |\n'),
    }, sources=HEADER + 'protocol/player-props.md\tpending\tB\t\t\n')
    errs = errors(root)
    assert any('PLPROP 1 ' in e for e in errs)
    assert any('BDPROP 2 ' in e for e in errs)
    assert not any('PLPROP 0 ' in e for e in errs)


def test_real_props_note_parses():
    props = check_manual.required_props(REPO)
    kinds = {kind for kind, _ in props}
    assert {'PLPROP', 'NPCPROP', 'BDPROP'} <= kinds
    assert len(check_manual.required_message_names(REPO)) > 100


def test_build_ids_need_rows_in_their_direction(tmp_path):
    source = 'version-profiles/plo-handled-ids-by-build.tsv'
    root = make_repo(tmp_path, {
        source: 'build\thandled_server_to_client_ids\nexample\t101-102,196\n',
        'manual/app-a.md': REF + (
            '# Appendix A. Messages\n\n## A.1 Client to server\n\n'
            '| Id | Name | Source |\n| --- | --- | --- |\n'
            f'| 101 | other direction | [bin] ({source}) |\n\n'
            '## A.2 Server to client\n\n'
            f'Ids 101, 102 and 196 are mentioned here [bin] ({source}).\n'
        ),
    }, sources=HEADER + f'{source}\tpending\tA\t\t\n')
    errs = errors(root)
    for mid in (101, 102, 196):
        assert any(f'PLO id {mid} ' in e for e in errs)


def test_build_ids_accept_named_and_unnamed_rows(tmp_path):
    source = 'version-profiles/plo-handled-ids-by-build.tsv'
    root = make_repo(tmp_path, {
        source: 'build\thandled_server_to_client_ids\nexample\t101-102,196\n',
        'manual/app-a.md': REF + (
            '# Appendix A. Messages\n\n## A.2 Server to client\n\n'
            '| Id | Name | Source |\n| --- | --- | --- |\n'
            f'| 101 | PLO_BOARDPACKET | [bin] ({source}) |\n'
            f'| 102 | PLO_FILE | [bin] ({source}) |\n'
            f'| 196 | (no name) | [bin] ({source}) |\n'
        ),
    }, sources=HEADER + f'{source}\tpending\tA\t\t\n')
    assert errors(root) == []


def test_build_pli_ids_are_checked_separately(tmp_path):
    source = 'version-profiles/pli-sent-ids-by-build-20x.tsv'
    root = make_repo(tmp_path, {
        source: 'build\tclient_to_server_ids_the_binary_can_send\nexample\t0-1,80\n',
        'manual/app-a.md': REF + (
            '# Appendix A. Messages\n\n## A.1 Client to server\n\n'
            '| Id | Name | Source |\n| --- | --- | --- |\n'
            f'| 0 | PLI_LEVELWARP | [bin] ({source}) |\n'
            f'| 1 | PLI_BOARDMODIFY | [bin] ({source}) |\n\n'
            '## A.2 Server to client\n\n'
            '| Id | Name | Source |\n| --- | --- | --- |\n'
            f'| 80 | other direction | [bin] ({source}) |\n'
        ),
    }, sources=HEADER + f'{source}\tpending\tA\t\t\n')
    errs = errors(root)
    assert len(errs) == 1
    assert 'PLI id 80 ' in errs[0]


def test_missing_source_heading_fragment_fails(tmp_path):
    root = make_repo(tmp_path, {
        'protocol/a.md': '# A\n\n## Present heading\n',
        'manual/01-x.md': REF + '# 1 X\n\nA fact [doc] (protocol/a.md#missing-heading).\n',
    }, sources=HEADER + 'protocol/a.md\tcited\t1\t\t\n')
    assert any('protocol/a.md#missing-heading' in e and 'does not resolve' in e
               for e in errors(root))


def test_code_fence_text_is_not_a_source_heading(tmp_path):
    root = make_repo(tmp_path, {
        'protocol/a.md': '# A\n\n```markdown\n## Not a heading\n```\n',
        'manual/01-x.md': REF + '# 1 X\n\nA fact [doc] (protocol/a.md#not-a-heading).\n',
    }, sources=HEADER + 'protocol/a.md\tcited\t1\t\t\n')
    assert any('protocol/a.md#not-a-heading' in e and 'does not resolve' in e
               for e in errors(root))


def test_existing_source_heading_forms_resolve(tmp_path):
    note = (
        '# A\n\n## Present heading\n\n## `Code` and **bold**!\n\n'
        '## Repeated\n\n## Repeated\n\n'
        '<a name="legacy-location"></a>\n\n'
        'Underlined heading\n------------------\n\n## café\n'
    )
    fragments = (
        'present-heading', 'code-and-bold', 'repeated', 'repeated-1',
        'legacy-location', 'underlined-heading', 'caf%C3%A9',
    )
    body = '\n\n'.join(f'A fact [doc] (protocol/a.md#{fragment}).'
                        for fragment in fragments)
    root = make_repo(tmp_path, {
        'protocol/a.md': note,
        'manual/01-x.md': REF + '# 1 X\n\n' + body + '\n',
    }, sources=HEADER + 'protocol/a.md\tcited\t1\t\t\n')
    assert errors(root) == []


def test_source_paths_without_fragments_keep_bibliography_contract():
    assert check_manual.split_sources(
        '`protocol/a.md#present-heading`; protocol/b.txt'
    ) == ['protocol/a.md', 'protocol/b.txt']


def test_literal_anchor_examples_do_not_create_targets(tmp_path):
    examples = (
        '`<a name="example-id"></a>`',
        r'\<a name="example-id"></a>',
        '<!--\n<a name="example-id"></a>\n-->',
        '    <a name="example-id"></a>',
        '<script>\n<a name="example-id"></a>\n</script>',
        '<textarea>\n<a name="example-id"></a>\n</textarea>',
    )
    for index, example in enumerate(examples):
        root = make_repo(tmp_path / str(index), {
            'protocol/a.md': '# A\n\n' + example + '\n',
            'manual/01-x.md': REF + '# 1 X\n\nA fact [doc] (protocol/a.md#example-id).\n',
        }, sources=HEADER + 'protocol/a.md\tcited\t1\t\t\n')
        assert any('protocol/a.md#example-id' in e for e in errors(root))


def test_inline_literal_comments_do_not_hide_following_headings(tmp_path):
    for index, title in enumerate(('Label `<!--` end', r'Label \<!-- end')):
        root = make_repo(tmp_path / str(index), {
            'protocol/a.md': '# A\n\n## ' + title + '\n\n## Following\n',
            'manual/01-x.md': REF + '# 1 X\n\nA fact [doc] (protocol/a.md#following).\n',
        }, sources=HEADER + 'protocol/a.md\tcited\t1\t\t\n')
        assert errors(root) == []


def test_source_markup_and_automatic_anchor_numbering(tmp_path):
    note = (
        '# A\n\n## `a_b` and _Word_\n\n## A  B\tC\n\n'
        '## [Readable](#a)\n\n## Evidence **[lab][bin]**\n\n'
        '## [Shown][dest]\n\n[dest]: #a\n\n'
        '<a name="repeat"></a>\n\n## Repeat\n\n## Repeat\n\n## Repeat-1\n'
    )
    fragments = (
        'a_b-and-word', 'a--bc', 'readable', 'evidence-labbin',
        'shown', 'repeat-1', 'repeat-1-1',
    )
    body = '\n\n'.join(f'A fact [doc] (protocol/a.md#{fragment}).'
                        for fragment in fragments)
    root = make_repo(tmp_path, {
        'protocol/a.md': note,
        'manual/01-x.md': REF + '# 1 X\n\n' + body + '\n',
    }, sources=HEADER + 'protocol/a.md\tcited\t1\t\t\n')
    assert errors(root) == []


def test_unsupported_and_invalid_fragments_are_diagnostics(tmp_path):
    cases = (
        ('# A\n\n## `unfinished\n', 'unfinished', 'cannot be checked'),
        ('# A\n', '%FF', 'not valid UTF-8'),
        ('# A\n', '%G0', 'malformed percent escape'),
        ('# A\n', '', 'requires a nonempty Markdown'),
    )
    for index, (note, fragment, diagnostic) in enumerate(cases):
        root = make_repo(tmp_path / str(index), {
            'protocol/a.md': note,
            'manual/01-x.md': REF + f'# 1 X\n\nA fact [doc] (protocol/a.md#{fragment}).\n',
        }, sources=HEADER + 'protocol/a.md\tcited\t1\t\t\n')
        assert any(diagnostic in e for e in errors(root))


def test_source_fragment_cannot_read_a_note_outside_repository(tmp_path):
    (tmp_path / 'outside.md').write_text('# Outside\n', encoding='utf-8')
    root = make_repo(tmp_path / 'repo', {
        'manual/01-x.md': REF + '# 1 X\n\nA fact [doc] (../outside.md#outside).\n',
    })
    assert any('not a repository path' in e for e in errors(root))


def test_authored_fixture_matches_observed_github_anchors(tmp_path):
    note = (HERE / 'fixtures' / 'source-fragments.md').read_text(encoding='utf-8')
    # Recorded from GitHub's rendered contents response for this authored file,
    # including its multiline Setext heading and visible URL autolink.
    fragments = (
        'source-fragment-checker-fixture', 'first-linesecond-line',
        'httpsexampleinvalid', 'a_b-and-word', 'a--b', 'caf%C3%A9',
        'legacy-location', 'repeated', 'repeated-1',
    )
    body = '\n\n'.join(f'A fact [doc] (protocol/a.md#{fragment}).'
                        for fragment in fragments)
    root = make_repo(tmp_path, {
        'protocol/a.md': note,
        'manual/01-x.md': REF + '# 1 X\n\n' + body + '\n',
    }, sources=HEADER + 'protocol/a.md\tcited\t1\t\t\n')
    assert errors(root) == []


def test_reference_definition_prefix_is_not_part_of_setext_heading(tmp_path):
    note = '# A\n\n[ref]: /url\nHeading\n---\n'
    root = make_repo(tmp_path, {
        'protocol/a.md': note,
        'manual/01-x.md': REF + '# 1 X\n\nA fact [doc] (protocol/a.md#heading).\n',
    }, sources=HEADER + 'protocol/a.md\tcited\t1\t\t\n')
    assert errors(root) == []
    index = check_manual.source_anchors(note)
    assert 'ref-urlheading' not in index['automatic']


def test_reference_definition_cannot_interrupt_started_setext_paragraph():
    index = check_manual.source_anchors('First\n[ref]: /url\nHeading\n---\n')
    assert index['headings'][0]['title'] == 'First\n[ref]: /url\nHeading'


def test_single_line_reference_titles_and_repeated_definitions_are_not_headings():
    index = check_manual.source_anchors(
        '[one]: /url "Title"\n[two]: <other>\nHeading\n---\n'
    )
    assert index['automatic'] == ['heading']
    assert index['unsupported'] == []


def test_definition_looking_ordinary_text_remains_part_of_heading():
    index = check_manual.source_anchors('[ref]: not a definition\nHeading\n---\n')
    assert index['headings'][0]['title'] == '[ref]: not a definition\nHeading'


def test_escaped_final_quote_does_not_complete_reference_title():
    definition = r'[ref]: /url "not closed\"'
    index = check_manual.source_anchors(definition + '\nHeading\n---\n')
    assert index['headings'][0]['title'] == definition + '\nHeading'


def test_escaped_label_closer_does_not_complete_reference_definition():
    definition = r'[ref\]: /url'
    index = check_manual.source_anchors(definition + '\nHeading\n---\n')
    assert index['headings'][0]['title'] == definition + '\nHeading'


def test_reference_labels_allow_escaped_bracket_and_backslash():
    for definition in (r'[ref\]]: /url', r'[ref\\]: /url'):
        index = check_manual.source_anchors(definition + '\nHeading\n---\n')
        assert index['automatic'] == ['heading']


def test_commented_headings_do_not_define_manual_references(tmp_path):
    root = make_repo(tmp_path, {
        'protocol/example.md': '# Example note\n',
        'manual/01-x.md': REF + (
            '<!--\n# 9 Commented chapter\n## 1.9 Fake section\n-->\n'
            '# 1 X\n\n## 1.1 Real section\n\n'
            'Example fact [bin] (protocol/example.md).\n\n'
            'See → §1.1, → §1.9, → App. D#1, → App. D#7 and → App. E.\n'
        ),
        'manual/app-d.md': STUB + (
            '<!--\n# Appendix E. Commented title\n### D#7 Fake entry\n-->\n'
            '# Appendix D. Real appendix\n\n### D#1 Real entry\n'
        ),
    }, sources=HEADER + 'protocol/example.md\tcited\t1\t\t\n')

    errs = errors(root)
    assert any('§1.9 does not resolve' in e for e in errs)
    assert any('App. D#7 does not resolve' in e for e in errs)
    assert any('App. E does not exist' in e for e in errs)
    assert not any('§1.1 does not resolve' in e or 'App. D#1' in e for e in errs)
    assert not any('not listed in its sections column' in e for e in errs)


def test_comment_fence_does_not_hide_real_manual_headings(tmp_path):
    root = make_repo(tmp_path, {'manual/01-x.md': REF + (
        '<!--\n```\nhidden example\n-->\n'
        '# 1 Real chapter\n\n## 1.1 Real section\n'
    )})
    report = check_manual.Report()
    [manual] = check_manual.load_manual(root, report)
    assert manual.number == '1'
    assert check_manual.collect_anchors([manual]) == ({'1', '1.1'}, set())


def test_indented_code_headings_do_not_define_manual_references(tmp_path):
    root = make_repo(tmp_path, {'manual/01-x.md': REF + (
        '    # 9 Example chapter\n\n# 1 Real chapter\n\n'
        '    ## 9.1 Example section\n    ### D#7 Example entry\n\n'
        '## 1.1 Real section\n'
    )})
    report = check_manual.Report()
    [manual] = check_manual.load_manual(root, report)
    assert manual.number == '1'
    assert check_manual.collect_anchors([manual]) == ({'1', '1.1'}, set())


def test_manual_fence_examples_cannot_define_section_anchors(tmp_path):
    root = make_repo(tmp_path, {
        'manual/01-x.md': REF + '# 1 Part\n\n'
        '~~~~markdown\n## 9.1 Example\n~~~\n## 9.2 Still an example\n~~~~\n\n'
        '````markdown\n## 9.3 Example\n```\n## 9.4 Still an example\n````\n\n'
        '## 1.1 Real section\n',
    })
    report = check_manual.Report()
    files = check_manual.load_manual(root, report)
    sections, entries = check_manual.collect_anchors(files)
    assert sections == {'1', '1.1'}
    assert not entries


def test_manual_fence_close_matches_canonical_space_tab_suffix(tmp_path):
    root = make_repo(tmp_path, {
        'manual/01-x.md': REF + '# 1 Part\n\n'
        '~~~~markdown\n~~~~\u00a0\n## 9.1 Still fenced\n~~~~ \t\n'
        '## 1.1 Real section\n',
    })
    files = check_manual.load_manual(root, check_manual.Report())
    assert check_manual.collect_anchors(files) == ({'1', '1.1'}, set())
