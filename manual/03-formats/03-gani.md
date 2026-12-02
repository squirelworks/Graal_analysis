<!-- manual: kind=reference status=draft -->
# 3.3 GANI animations

A GANI file is the text animation format that GraalShop reads and writes and that clients load from `levels/ganis/`. This chapter gives its grammar as the editor reads it; how a client plays a GANI is in → §4.

> Status: draft. The grammar is from the GraalShop reader and writer and checked against client sample files; the separate exact-input Mac v5 loader result is scoped in §3.3.7, and the public 2.1.0.0 field counts are in §3.3.9.

## 3.3.1 File

A gani is a text file of keyword lines. The rules below give the general form and the samples it was checked against [bin] (formats/gani.txt).

| Rule | Detail | Source |
| --- | --- | --- |
| form | line-oriented text; the first line is the discriminator | [bin] (formats/gani.txt) |
| case | the parser lowercases each line before comparing keywords; the writer emits uppercase keywords and space-padded columns | [bin] (formats/gani.txt) |
| samples | client samples under `levels/ganis/` and `levels/bomys/` match the sprite dialect, including files that omit the signature | [file] (formats/gani.txt) |

The first line tells sprite mode from movie mode. Each row gives one signature, the mode value it sets and the body that follows [bin] (formats/gani.txt).

| First line | Mode value | Body | Source |
| --- | --- | --- | --- |
| `GANI0001` | 0 | sprite table, header, `ANI` … `ANIEND` (sprite mode) | [bin] (formats/gani.txt) |
| `GANI0002` | 1 | sprite table, header, `MOVIE` … `MOVIEEND` (movie mode) | [bin] (formats/gani.txt) |

## 3.3.2 Grammar

The grammar as the editor accepts it [bin] (formats/gani.txt):

```
file        := signature? sprite* header* body
signature   := "GANI0001" | "GANI0002"
sprite      := "SPRITE" id sheet x y w h description
             | "ATTACHSPRITE"  id parent dx dy
             | "ATTACHSPRITE2" id parent dx dy
header      := "LOOP" | "CONTINUOUS" | "SINGLEDIRECTION"
             | "SETBACKTO" name
             | "BACKCOLOR" "#" hex6
             | "FRAMES" count
             | "DEFAULTHEAD" file | "DEFAULTBODY" file
             | "DEFAULTPARAM"n value | "DEFAULTATTR"n value
             | "COLOREFFECT" id args | "ZOOMEFFECT" id args
             | "ROTATEEFFECT" id args
             | "STRETCHXEFFECT" id args | "STRETCHYEFFECT" id args
             | "EFFECTMODE" id args
body        := ani | movie
ani         := "ANI" step* "ANIEND"
movie       := "MOVIE" actor* "MOVIEEND"
actor       := "ACTOR" kind name frame* "ACTOREND"
kind        := "CHAR" | "SPRITE" | "SOUND" | "TEXT"
frame       := "FRAME" index token ("," token)*
step        := placement ("," placement)* | "WAIT" n | "PLAYSOUND" name x y
placement   := spriteId x y | "PARAM"n x y | "ATTR"n x y
script      := "SCRIPT" rawlines "SCRIPTEND"
```

In `DEFAULTPARAM`, `DEFAULTATTR`, `PARAM` and `ATTR` the slot number is glued to the keyword, as in `DEFAULTATTR1 hat0.png` and `PARAM1 0 0`; every GANI in the NewWorld beta and NewMain folders is written this way [file][doc] (client-internals/graal-wiki-crosscheck-2026-11-11.md#where-the-wiki-corrects-or-extends-this-repo).

## 3.3.3 Sprite rows

Sprite rows cut images out of sheets. The rules below give their fields, the column widths the writer uses, and how attached sprites work [bin] (formats/gani.txt).

| Rule | Detail | Source |
| --- | --- | --- |
| `SPRITE` | id, sheet, x, y, w, h, description | [bin] (formats/gani.txt) |
| columns | the writer pads the id to 4, the sheet name to 14, and x, y, w and h to 4, then writes the description | [bin] (formats/gani.txt) |
| `ATTACHSPRITE`, `ATTACHSPRITE2` | hang a sprite on a parent sprite with a pixel offset; they are not a second sheet | [bin] (formats/gani.txt) |

Client files therefore look like this [file] (formats/gani.txt):

```
SPRITE    0         SPRITES    0    0   24   12 shadow
SPRITE  200            HEAD    0    0   32   32 head up
SPRITE   20           SWORD   62    0   28   28 sword
```

## 3.3.4 Header

The header keywords set how an animation plays. Each row gives a keyword and its meaning; some are written in only one mode [bin] (formats/gani.txt).

| Keyword | Meaning | Source |
| --- | --- | --- |
| `LOOP`, `CONTINUOUS` | playback flags | [bin] (formats/gani.txt) |
| `SINGLEDIRECTION` | each step holds one row instead of four; written only in sprite mode | [bin] (formats/gani.txt) |
| `FRAMES` | frame count; written only in movie mode | [bin] (formats/gani.txt) |
| `SETBACKTO` | names the GANI to return to | [bin] (formats/gani.txt) |
| `BACKCOLOR` | a `#rrggbb` fill behind the editor preview | [bin] (formats/gani.txt) |
| `DEFAULTHEAD`, `DEFAULTBODY` | reload the head and body images | [bin] (formats/gani.txt) |
| `DEFAULTPARAM`, `DEFAULTATTR` | seed the 30-row attribute grid | [bin] (formats/gani.txt) |
| `COLOREFFECT`, `ZOOMEFFECT`, `ROTATEEFFECT`, `STRETCHXEFFECT`, `STRETCHYEFFECT`, `EFFECTMODE` | stored as an id plus arguments and applied at blit time | [bin] (formats/gani.txt) |
| `SCRIPT` … `SCRIPTEND` | copied through as text; the editor does not execute it | [bin] (formats/gani.txt) |
| `ROTATEPROJECTILE` | from 6.036: a projectile drawn with this GANI is turned to its flight path; the GANI must also be `SINGLEDIRECTION` and drawn facing right; not yet seen in a binary | [doc] (client-internals/graal-wiki-crosscheck-2026-11-11.md#where-the-wiki-corrects-or-extends-this-repo) |

The `DEFAULT*` rows describe the gani editor. The 4.20r8, 5.12 and 6.03r7 clients store `DEFAULTHEAD`, `DEFAULTBODY`, `DEFAULTPARAM1`–`8` and `DEFAULTATTR1`–`9` but never read them when drawing or fetching files [bin] (protocol/lab-baddyprops-ganiscript-156-2026-11-19.md#default-gani-lines-static-follow-up-g261-2026-11-25).

## 3.3.5 Sprite mode body

In sprite mode the body is a list of steps. The rules below say what a step can hold and how directions are laid out [bin] (formats/gani.txt).

| Rule | Detail | Source |
| --- | --- | --- |
| bounds | `ANI` opens the step list and `ANIEND` closes it | [bin] (formats/gani.txt) |
| step | a comma-separated placement row, a `WAIT` hold, or a `PLAYSOUND name x y` cue | [bin] (formats/gani.txt) |
| placement | a sprite id plus x and y, or a `PARAM` or `ATTR` slot plus x and y | [bin] (formats/gani.txt) |
| directions | a step holds four direction rows, or one row when `SINGLEDIRECTION` is set | [bin] (formats/gani.txt) |
| wait | the wait counter starts at 1; each `WAIT` adds to it | [bin] (formats/gani.txt) |

## 3.3.6 Movie mode body

In movie mode the body is a list of actors, each with its own frames. The rules below give that structure [bin] (formats/gani.txt).

| Rule | Detail | Source |
| --- | --- | --- |
| bounds | `MOVIE` opens the actor list and `MOVIEEND` closes it | [bin] (formats/gani.txt) |
| actor | `ACTOR kind name`, a run of `FRAME` lines, `ACTOREND`; the serialized kind words are `CHAR`, `SPRITE`, `SOUND` and `TEXT` | [bin] (formats/gani.txt); [doc] (tools/graalshop.md#movie-mode-file-grammar) |
| internal actor kind | the published static description maps internal values 0 CHAR, 1 SPRITE, 2 SOUND, 3 TEXT; these internal values do not replace the kind words in the file grammar | [bin] (formats/gani.txt) |
| frame | an index and a comma-separated token list; the tokens become `key=value` strings on the actor's frame record | [bin] (formats/gani.txt) |

The packaged tutorial movie inspected in Classic+ 1.13 and Era+ 1.0 has identical text in the two copies. Its SPRITE actor uses lowercase `true` for `visible`; its TEXT actor uses lowercase `true` for `centered`, `shaded`, `visible` and `wordwrap`, and lowercase `false` for `bold`, `italic`, `rightaligned`, `strikeout` and `underline`. These are literal declarations in one sample, not a parser acceptance or playback test. Saved movie existence had already been reported; this is mobile attribution and spelling corroboration. [file][doc] (tools/graalshop.md#shipped-movie-sample-and-remaining-limits)

The sample supplies no CHAR indexed-key spelling, coordinate units, frame duration, native interpolation or editor identity. The conflicting editor attributions remain open in App. E#612. [file][doc] (tools/graalshop.md#shipped-movie-sample-and-remaining-limits)

## 3.3.7 Shared Mac v5 loader boundary

The shared PowerPC v5 main executable, including an archive copy labelled 5.12, was inspected statically; matching bytes do not authenticate release labels. ANI collects comma-delimited placement records into a group requiring four records, or one with SINGLEDIRECTION. ANIEND accepts a sufficient group and discards an incomplete one. End of input destroys a still-current group rather than establishing its commitment. [bin] (client-internals/macos-v5-animation-group-lifecycle.md)

The public 2.1.0.0 image uses the same direction count: a step starts at four rows, `SINGLEDIRECTION` changes it to one, and `ANIEND` drops a group that has fewer rows than that count. [bin] (client-internals/graal2002-level-open.md#gani-direction-count)

WAIT adds duration to an existing group. PLAYSOUND stores a resource reference, the current duration and two default fields; both optional numeric arguments must exist to replace those defaults. These storage observations do not prove units, scheduling, audible playback or rendering. SCRIPT collects text through SCRIPTEND or end of input; this loader body does not run an interpreter. Native runtime acceptance, full placement grammar, numeric/tokenizer helpers and GS1/GS2 execution remain untested here. [bin] (client-internals/macos-v5-animation-group-lifecycle.md)


A selected helper before shared-v5 GANI comparisons scans both endpoints for source bytes whose low seven bits equal 32, matching in-range byte values 32 and 160 [bin] (client-internals/macos-v5-animation-group-lifecycle.md#selected-endpoint-byte-predicate).

Its range delegate adjusts negative start and excessive end, clears the output slot and forwards a construction request only when end minus start is positive. The next construction helper is unread; copied/returned text, fallback state, ownership, encoding, tokenization, numeric conversion and runtime remain open [bin] (client-internals/macos-v5-animation-group-lifecycle.md#selected-extraction-range-request).

## 3.3.8 Direct symbolic placement evidence

Classic+ 1.13 and Era+ 1.0 share two inspected resource forms with uppercase `PARAM1` as the first field of a three-field ANI placement group, followed by two positive integer coordinate spellings. Each form declares `SINGLEDIRECTION` and has two comma-separated groups in one ANI row; the symbolic group occurs first in one form and second in the other. These are direct placements, distinct from symbolic SPRITE sheet references. [file] (formats/ios-gani-param1-placements.md#field-context)

Preserving the file requires keeping the symbolic reference distinct from numeric sprite zero; this does not establish native resolution or rendering. Other slots/case variants, negative or fractional native-coordinate acceptance, default direction behavior, timing and playback remain unverified. Independently authored parse/serialize and fallback tests establish consumer behavior, not a native oracle. [file][doc] (formats/ios-gani-param1-placements.md#useful-preservation-contract); [file] (formats/ios-gani-param1-placements.md#limits-and-next-questions)

The current core, Seihai and servertools implementations already retain the symbolic reference separately from zero, skip unresolved symbols before drawing/bounds lookup, and serialize it through the actual LAT editor writer. The selected servertools core/draw release contains that typed reference. GCR readers use a separate negative sentinel and reject it before numeric lookup; no ANI serializer is provided by those reader APIs. Existing Rust test definitions were audited without reexecution; an independent 14-assertion GCR parser/lookup control passed, without rendering or round-trip claims. This bounded consumer reconciliation does not establish native resolution or playback. [doc] (formats/ios-gani-param1-placements.md#consumer-reconciliation-2026-11-21)

## 3.3.9 Public 2.1.0.0 field counts

The public 2.1.0.0 image stores these fields. Playback and units were not established; a later bounded static comparison covers the selected ver7 and v22 images [bin] (client-internals/v2100-gani-reader.md). The selected count minima are now statically bound after first-keyword deletion; error and runtime acceptance behavior remain separate [bin] (client-internals/v2100-gani-reader.md#keyword-removal-and-field-counts-static-follow-up-2026-11-23).

| Rule | Detail | Source |
| --- | --- | --- |
| `PLAYSOUND` | field 1 is the sound name; the two floating-point slots are `1.5` and `2.0` unless the line has more than three fields, in which case fields 2 and 3 replace them | [bin] (client-internals/v2100-gani-reader.md#playsound) |
| `WAIT` | field 1 is an integer added to the open frame's counter; the counter's start was not read | [bin] (client-internals/v2100-gani-reader.md#wait-and-a-placement) |
| placement | a comma piece is kept only at exactly three fields; the second and third are integers. The first is a sprite id or `PARAM`/`ATTR` plus an integer tail, stored in separate index fields; a found sprite or a positive prefix index is needed | [bin] (client-internals/v2100-gani-reader.md#wait-and-a-placement); [bin] (client-internals/v2100-gani-reader.md#placement-prefixes-static-follow-up-2026-11-23) |
| `SPRITE` | an integer, a text name, and four integers; a further field is not stored | [bin] (client-internals/v2100-gani-reader.md#sprite-coloreffect-zoomeffect) |
| `SPRITE` count | at least six fields remaining after keyword removal, statically verified | [bin] (client-internals/v2100-gani-reader.md#keyword-removal-and-field-counts-static-follow-up-2026-11-23) |
| `COLOREFFECT` | an integer and four floating-point values when that integer finds a stored sprite; a miss stores nothing | [bin] (client-internals/v2100-gani-reader.md#sprite-coloreffect-zoomeffect) |
| `COLOREFFECT` count | at least five fields remaining after keyword removal, statically verified | [bin] (client-internals/v2100-gani-reader.md#keyword-removal-and-field-counts-static-follow-up-2026-11-23) |
| `ZOOMEFFECT` | an integer and one floating-point value, with the same sprite test | [bin] (client-internals/v2100-gani-reader.md#sprite-coloreffect-zoomeffect) |
| `ZOOMEFFECT` count | at least two fields remaining after keyword removal, statically verified | [bin] (client-internals/v2100-gani-reader.md#keyword-removal-and-field-counts-static-follow-up-2026-11-23) |
| `SETBACKTO` | one text field | [bin] (client-internals/v2100-gani-reader.md#sprite-coloreffect-zoomeffect) |
| `SETBACKTO` count | at least one field remaining after keyword removal, statically verified | [bin] (client-internals/v2100-gani-reader.md#keyword-removal-and-field-counts-static-follow-up-2026-11-23) |
| ignored lines | a line that is not one of these words is not stored; `ATTACHSPRITE` is not tested | [bin] (client-internals/v2100-gani-reader.md#sprite-coloreffect-zoomeffect) |

The prefix follow-up binds raw five-/four-byte literals and the normal instruction paths in the selected archive-labelled public image (embedded 2.1.0.0, matching the published byte count). It closes G144's spelling question for that input, without establishing vendor authenticity, all same-version builds, rendering-time parameter/attribute resolution, malformed-number recovery or index upper bounds [file][bin] (client-internals/v2100-gani-reader.md#placement-prefixes-static-follow-up-2026-11-23).

The same selected reader's header-word follow-up recovers `ANI` and `LOOP`: `ANI` sets the parser's animation-block mode, and the block's `ANIEND` path processes the pending direction group and clears that mode. `LOOP` sets a byte distinct from the `CONTINUOUS` and `SINGLEDIRECTION` stores; only the selected `SINGLEDIRECTION` branch changes the minimum direction count from four to one. These observations close G145's word-recovery question, without proving rendered repetition, flag defaults/interactions or malformed/EOF behavior. G147's later comparison covers these documented normal-path contracts in selected ver7/v22 inputs [file][bin] (client-internals/v2100-gani-reader.md#block-opener-and-third-flag-static-follow-up-2026-11-23).

The G147 comparison separately binds the selected public image, ver7 (embedded 2.1.0.0) and v22 (embedded 2.1.0.4). Their inspected normal branches agree on the mode/flag stores and four/one minimum, WAIT/PLAYSOUND counter/default/pair handling, PARAM/ATTR placement gates, first-keyword deletion and post-removal minima, and SCRIPT collection boundary. This is a finite storage-contract comparison, not whole-reader/callee/runtime equivalence or a malformed-input guarantee. No original program was run [file][bin] (client-internals/v2100-gani-reader.md#selected-reader-comparison-with-ver7-and-v22-2026-11-24).

For G146, the tokenizer's concrete `TStringList` receiver and actual register arguments resolve the intervening operation as deletion at index zero. It removes the already-read keyword, decrements the count returned by the getter and moves later entries down before the four threshold checks. This promotes only the selected normal-path count claims; callbacks/errors, malformed/numeric domains, allocation safety and runtime/rendering effects are unproved [bin] (client-internals/v2100-gani-reader.md#keyword-removal-and-field-counts-static-follow-up-2026-11-23).
