# Graal Technical Reference Manual

Version 0.0.9. The target is 1.0.0; the specification and the roadmap to it are in issue #191.

Find exact login, staff-tool and service identities in the [version token map](../VERSION-TOKENS.md), generated from the [canonical catalogue](../client-internals/version-token-catalogue.md). Shared values do not identify a unique build; read each association's evidence and role.

This folder is the reference manual for Graal itself: clients, wire protocol, file formats, servers, listserver, RC and NC, NPC scripting, Graal3D, the Torque-era clients and tools. It is organised by subject, not by note. Start with `00-conventions.md`, which fixes scope, numbering, citation and notation.

## Layout

| File | Part |
| --- | --- |
| `00-conventions.md` | 0 Front matter and conventions |
| `01-builds.md` | I Client generations and builds |
| `02-protocol/` | II Wire protocol (§2.1 to §2.10) |
| `03-formats/` | III File formats (§3.1 to §3.10) |
| `04-behaviour/` | IV Client behaviour by version (§4.1 to §4.12) |
| `05-servers.md` | V Game servers |
| `06-listserver.md` | VI Listserver |
| `07-rc-nc.md` | VII RC and NC |
| `08-scripting/` | VIII NPC scripting (§8.1 to §8.5; §8.5 is 3D scripting) |
| `09-graal3d.md` | IX Graal3D (2000) |
| `10-torque.md` | X Torque-era 3D |
| `11-tools.md` | XI Tools and the formats they define |
| `app-a-messages.md` … `app-g-tags.md` | Appendices A to G; App. E holds only the open questions, and its §E.12 lists where each settled answer now sits in the chapters |
| `sources.tsv` | the source map: every note, `pending`, `cited` or `excluded` |

## Status

| Work-plan PR | Content | State |
| --- | --- | --- |
| 1 | skeleton, conventions, tag legend, source map, checker, CI | done |
| 2 | Part I + App. C | done |
| 3 | Part II §2.1–2.3 | done |
| 4 | Part II §2.4 + App. A | done |
| 5 | Part II §2.5 | done |
| 6 | Part II §2.6 + App. B | done |
| 6b | Part II §2.7–2.10 | done |
| 7, 8 | Part III | done (#197) |
| 9, 10 | Part IV | done (#207, #209, #210, #211) |
| 11 | Parts V to VII | done (#204) |
| 12 | Part VIII | done (#196) |
| 13 | Parts IX, X | done (#205) |
| 14 | Part XI + App. D, E | done |
| 15 | audit and PDF build | done: `check_manual.py --final` passes; `manual/pdf/graal-trm-0.0.3.pdf` built with `build_manual.py` from commit b8643ec, 347 pages A4 |
| 16 | coverage audit and 0.0.4 | done: every flagged note carried or given a reason, `check_carry.py` in CI; `manual/pdf/graal-trm-0.0.4.pdf` built with `build_manual.py --version 0.0.4` from commit 3a700ad, 377 pages A4 |
| 17 | research publication and 0.0.5 | done: the 0.0.5 research merged (#372), reading syntheses for Parts I, II, IV, VIII and X, `coverage.py` as a report; `manual/pdf/graal-trm-0.0.5.pdf` built with `build_manual.py --version 0.0.5` from commit 4cd8153, 304 pages (A4, with nine A4 landscape pages for six wide tables and one A3 landscape page for the §0.12 system map), with bookmarks, footnoted sources and a reading paragraph before every table; the print set is `graal-trm-0.0.5-print-a4.pdf` plus `graal-trm-0.0.5-a3-inserts.pdf` |
| 18 | research publication and 0.0.6 | done: the research merged since 0.0.5 carried, App. E rewritten as a discussion of each unknown; `manual/pdf/graal-trm-0.0.6.pdf` built with `build_manual.py --version 0.0.6` from commit b0e16ee, 379 pages (A4, with eight wide tables on A4 landscape pages and the §0.12 system map on one A3 landscape page); the print set is `graal-trm-0.0.6-print-a4.pdf` plus `graal-trm-0.0.6-a3-inserts.pdf` |
| 19 | coverage explanations and 0.0.7 | done: the work merged since 0.0.6 carried (input chapter, fuzz results, App. E down to 32 open entries), every coverage miss of Parts 0, III, V, VI, VII, IX, XI and App. G carried or explained in `coverage-explained.tsv`; `manual/pdf/graal-trm-0.0.7.pdf` built with `build_manual.py --version 0.0.7` from commit 67562fb, 394 pages (A4, with nine wide tables on A4 landscape pages and the §0.12 system map on one A3 landscape page); the print set is `graal-trm-0.0.7-print-a4.pdf` plus `graal-trm-0.0.7-a3-inserts.pdf` |
| 20 | coverage passes and 0.0.8 | done: the work merged since 0.0.7 carried (the final App. E batches, down to 27 open entries), every coverage miss of Parts 0 to XI and App. G carried or explained in `coverage-explained.tsv`; `manual/pdf/graal-trm-0.0.8.pdf` built with `build_manual.py --version 0.0.8` from commit 2dbf2fb, 415 pages (A4, wide tables on A4 landscape pages, the §0.12 system map on one A3 landscape page); the print set is `graal-trm-0.0.8-print-a4.pdf` plus `graal-trm-0.0.8-a3-inserts.pdf` |

## Checks

```
python tools/manual/check_manual.py
python tools/manual/check_carry.py
python tools/manual/coverage.py --notes
python -m pytest tools/manual -q
```

`coverage.py` lists every distinctive term of a cited note that the manual does not contain, per Part. It is a report, not a gate, until the coverage passes toward 1.0.0 have carried each miss or explained it in `manual/coverage-explained.tsv` (issue #191).

`python tools/manual/build_manual.py` builds the PDF on Linux, macOS or Windows: pandoc turns the chapters into one HTML page, then Chromium (through the `playwright` package) prints it to A4 at `manual/pdf/graal-trm.pdf`, and `pypdf` adds the bookmarks (Parts, chapters and sections) from the headings. In the PDF, each citation becomes a numbered superscript and the cited notes are listed in a closing Sources chapter that links to the repository; table columns named `Source` or `Sources` are selected for folding when at least half their nonempty cells contain recognized citations. When at least one non-folded column remains, their content and citation markers move into that remaining column; this does not describe tables where every column is selected. Before printing, the build measures every table: one that cannot fit a portrait A4 page without overflowing, or that has six or more columns and would be squashed below two thirds of its natural width, is printed with its heading and reading paragraph on an A4 landscape page, and on A3 landscape if even that is too narrow; the build fails if any table is still wider than its page. A figure can ask for A3 itself by sitting in a `<div class="page-wider">`, as the §0.12 system map does (its source is `manual/figures/system-map.svg`). When the PDF has any A3 page, the build also writes a print set beside it: `graal-trm-X-a3-inserts.pdf` holds the A3 pages, and `graal-trm-X-print-a4.pdf` is the full edition with each A3 page replaced by an A4 page that says which insert goes there, so an A4 printer runs the book and the inserts go to an A3 printer. The page numbers and bookmarks are the same in all three files. The Markdown here keeps every citation on its own line. `--version X` puts the version on the title page and names the file `graal-trm-X.pdf`; `--out` writes it elsewhere. It needs pandoc (or `pip install pypandoc_binary`), `pip install playwright pypdf`, and `python -m playwright install chromium`. CI builds the PDF on `ubuntu-latest` only in the `manual-pdf` job and keeps the generated PDFs as a workflow artifact. The PDF is committed to `manual/pdf/` only when the owner asks for a build (work-plan PR 15). No tag or release is made from this folder without the owner's go-ahead.
