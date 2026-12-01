<!-- manual: kind=reference status=draft -->
# 3.1 Levels: Z3-V1, GR-V1, GLEVNW01

A Graal level is one 64×64 board of tiles plus its links, baddies, NPCs, chests and signs. Three file families carry it: the binary Z3-V1 (`.zelda`) and GR-V1 (`.graal`) formats, and the text GLEVNW01 (`.nw`) format. The wire form of a board is in → §2.

> Status: draft. The 2.05 GR-V reader and writer and the 2.31 reader are measured; the 2.05 loader's Z3-V1 path and every build after 2.31 are not.

## 3.1.0 Format selection

Graal has three level formats, and the same file can carry the wrong extension. The rules below say how the client and the server pick a loader, and why a reader has to trust the magic over the name [2.05] (formats/level-binary.md); [srv] (formats/glevnw01.txt).

| Item | Rule | Source |
| --- | --- | --- |
| magics in the 2.05 string table | `Z3-V1.03`, `Z3-V1.04`, `GR-V1.00` to `GR-V1.03`, `GLEVNW01`; each set appears three times, one copy next to the GWEBL001 cache code (→ §3.8) | [2.05] (formats/level-binary.md) |
| server loader | picks the loader from the extension `.nw`, `.graal` or `.zelda`; for an unknown extension, from the 8-byte magic | [srv] (formats/glevnw01.txt) |
| server magic fallback | `GLEVNW01` → text loader; `GR-V1.01`, `GR-V1.02`, `GR-V1.03` → binary Graal loader; `Z3-V1.03`, `Z3-V1.04` → Zelda loader | [srv] (formats/glevnw01.txt) |
| real files | a reader must decide by the magic, not the extension: `.zelda` names hold GR-V1 files and `.graal` names hold `Z3-V1.04` files | [test] (formats/level-binary.md#z3-v1-differences) ; [test] (client-internals/decomp-findings-2026-10-25-j/03-extensions-and-magic.md) |
| `.zelda` names | 694 of 801 distinct `.zelda`-named files in the old builds are `GR-V1.00` to `GR-V1.03`; 1st Graal's 16 levels are all `Z3-V1.04` under `.graal` names | [test] (client-internals/decomp-findings-2026-10-25-j/03-extensions-and-magic.md); [test] (client-internals/decomp-findings-2026-10-25-j/by-build.tsv) |
| client magics | every client tested, 1st Graal to 2.31 and the NewWorld betas, carries `Z3-V1.03` and `Z3-V1.04` and no third `Z3-V1` revision; the 1st Graal and 1.39 loaders compare the 8 magic bytes only | [bin] (client-internals/decomp-findings-2026-10-25-j/03-extensions-and-magic.md) |
| 2.05 writer | always writes `GR-V1.03` for a level that is not saved as `.nw` | [2.05] (formats/level-binary.md#open) |
| 2.31 writer | writes `GR-V1.04` only when the level has a height map, `GR-V1.03` otherwise | [2.31] (formats/level-binary-client.md#gr-v104-231) |
| Mac 4.04r2 board dispatch | the routine reads 8 header bytes and compares them: `GLEVNW01` has its own handler; every other header, including an unknown one, takes a common path that passes 12, or 13 for `GR-V1.02` and `GR-V1.03`; it has no `GR-V1.04` comparison. This is not a whitelist; the downstream follow-up binds 12/13 to packed tokens including a control bit, not an unqualified literal tile width | [bin][inf] (formats/gmap-heights-mac-ppc.md#404r2-board-header-dispatch) |
| Mac selected packed decoder | low-bit token extraction uses the supplied 12/13 width; count-one, repeated-value and paired-value paths write 16-bit entries with a 4096-entry completion test. The byte-copy helper is bound to memcpy; header/token comparison uses strlen/memcmp. Copy counts and completion are not whole-file rejection or rendering guarantees | [bin] (formats/gmap-heights-mac-ppc.md#selected-packed-board-helper) |
| Mac selected text BOARD | uses the fourth numeric result for a target-record lookup, then under shown x/y/width/text-length comparisons combines two nonnegative character-map indices as first shifted six bits plus second and stores 16-bit row values. Mapping alphabet, full allocation/conversion and runtime behavior remain open | [bin] (formats/gmap-heights-mac-ppc.md#selected-text-board-record-path) |
| Mac selected BOARD integer helper | all four numeric fields share an empty-string minus-one branch, exact true/false shortcuts, lowercase 0x suffix to imported strtoul with base sixteen/null end pointer, otherwise imported atol. A zero primitive result is retained only for exact 0/0x0; false returns zero earlier. No post-call end-pointer/errno test is shown; full grammar, overflow, other callers and runtime acceptance remain open | [bin] (formats/gmap-heights-mac-ppc.md#selected-text-board-integer-helper) |
| Mac selected text token builder | splits on literal byte 0x20; trims initial input and each remainder using a low-seven-bit comparison to 0x20, removing boundary 0x20/0xA0 bytes. Extracted tokens are not separately trimmed, so internal pre-delimiter 0xA0 can remain. No quote-state grouping/unescaping appears in this loop, and the selected token constructor shares substring storage without case conversion. Upstream source construction and other line paths, encoding, embedded NUL, full quote/case policy and runtime acceptance remain open | [bin] (formats/gmap-heights-mac-ppc.md#selected-text-token-construction) |
| Mac selected text input acquisition | the guarded handler resets its input cursor for a header line, then builds remaining lines from the same input. Scan ends at LF/logical end, excludes one terminal CR, advances/clamps the cursor. Counted copying has a positive-count one-million-byte guard, not a file-size/full-line guarantee. Nonempty results append; empty results append only if the advanced cursor is below logical end minus one. Physical allocation, input construction, encoding, embedded NUL, exceptions, full EOF/file validity and runtime remain open | [bin] (formats/gmap-heights-mac-ppc.md#selected-in-memory-header-and-line-acquisition) |
| public 2.1.0.0 open | eight-byte whitelist: `Z3-V1.03`, `Z3-V1.04`, `GR-V1.00` to `GR-V1.03`, `GLEVNW01`. Any other header shows `Warning` / `Unsupported file type!` and does not load. A match clears 64 by 64, rewinds, parses, and sets `Level loaded` | [bin] (client-internals/graal2002-level-open.md#open-gate) |
| public 2.1.0.0 local enter | logs `Player enters local level ` plus the name, then applies the same seven magics. A mismatch stores a flag and the constant 40 and does not swap the level | [bin] (client-internals/graal2002-level-open.md#local-enter) |
| ver7 file body | same 12/13 board split. The traced body stores link and sign records and does not construct baddy objects or four-field chest records | [bin] (client-internals/graal2002-level-open.md#what-the-parser-stores) |
| v22 missing file | when the name lookup and the opener are both empty and a mode field equals 2, the client writes eight bytes `GLEVNW01` and loads that stream. Another mode value does not load | [bin] (client-internals/graal2002-level-open.md#v22-when-the-file-is-missing) |

A level name with no extension is a separate question. The rules below say what clients do with such a name, what the editor adds, and which builds were read to establish it [bin] (client-internals/bare-level-names.md#findings).

| Rule | Detail | Source |
| --- | --- | --- |
| bare names | no client adds `.zelda` to a level name without an extension, and none swaps `.zelda` for `.graal` when a file is missing; a link or warp loads the name as written | [bin] (client-internals/bare-level-names.md#findings) |
| editor | the editor's open and save buttons (and from 1.3 the snapshot save) add `.graal` to a name typed without an extension | [bin] (client-internals/bare-level-names.md#findings) |
| built-in names | 1st to 9th Graal compare the current level with fixed names such as `level1.zelda` and `cave2.zelda` or warp to them | [bin] (client-internals/bare-level-names.md#findings) |
| scope | read in 26 Windows builds, 1st Graal to 1.32 and 2.05; that the loader uses the name unchanged is inferred | [bin][inf] (client-internals/bare-level-names.md#confirmed-inferred-not-tested) |

Which builds accept which magics is in the build catalogue (→ §1.1).

## 3.1.1 Z3-V1 (.zelda)

Z3-V1 is the Zelda Online level family. Its board coding is that of GR-V1 (→ §3.1.2.1); only the code width and the sections differ.

### 3.1.1.1 Layout

A Zelda-era level is a run of sections in a fixed order with no index. The table gives the sections in file order and the shape of each, so a reader can walk the file from top to bottom [srv] (formats/level-binary.md#layout).

| Order | Section | Shape | Source |
| --- | --- | --- | --- |
| 1 | magic | `char[8]`: `Z3-V1.02`, `Z3-V1.03` or `Z3-V1.04` | [srv] (formats/level-binary.md#layout) |
| 2 | board | bit stream until 4096 tiles are produced (→ §3.1.2.1) | [srv] (formats/level-binary.md#layout) |
| 3 | links | text lines until `#` or an empty line (→ §3.1.2.3) | [srv] (formats/level-binary.md#layout) |
| 4 | baddies | binary records until `FF FF FF` (→ §3.1.1.2) | [srv] (formats/level-binary.md#layout) |
| 5 | signs | text until an empty line or end of file (→ §3.1.2.6) | [srv] (formats/level-binary.md#layout) |

Z3-V1 has **no NPC section and no chest section** [srv] (formats/level-binary.md#z3-v1-differences).

### 3.1.1.2 Revisions

The three Z3 revisions differ in the width of a board code and in the baddy record. Each row gives one revision and the builds that read it [srv][test] (formats/level-binary.md#z3-v1-differences).

| Magic | Code width | Baddy record | Readers | Source |
| --- | --- | --- | --- | --- |
| `Z3-V1.02` | 11 bits | 4 bytes, last byte always `\n` | only the 1998 Java Zelda Online games; no real file is in the notes | [srv][test] (formats/level-binary.md#z3-v1-differences); [src] (formats/grv1-decoder/README.md) |
| `Z3-V1.03` | 12 bits | 4 bytes: `x y type` then an empty line rest; no verse line | Zelda Online, Delphi and later clients, server | [srv][test] (formats/level-binary.md#z3-v1-differences) |
| `Z3-V1.04` | 12 bits | `x y type` then the verse line (→ §3.1.2.4) | Delphi and later clients, server | [srv][test] (formats/level-binary.md#z3-v1-differences) |

The rules below come from parsing real Z3 files. They cover details the layout leaves open: number formats, arrival coordinates and the bytes of a baddy [test] (formats/level-binary.md#z3-v1-differences).

| Rule | Detail | Source |
| --- | --- | --- |
| link numbers | `Z3-V1.03` links are written with decimals (`31.0 42.0 2.0 1.0 43.5 41.0`), so the numbers are floating point | [test] (formats/level-binary.md#z3-v1-differences) |
| negative arrival | a negative `newx` or `newy` means "keep the player's own coordinate" | [test] (formats/level-binary.md#z3-v1-differences) |
| baddy bytes | the three raw bytes `x y type` are taken before the line end is looked for, because `0x0A` can be an `x` or a `y` | [test] (formats/level-binary.md#z3-v1-differences) |
| baddy types | values 0 to 6 occur; Zelda Online's names for them are green, blue and red soldier, shot soldier, swamp soldier, jumping hare, octopus | [test] (formats/level-binary.md#z3-v1-differences) |
| link destinations | no destination name contains a space; `Z3-V1.03` links name `.zelda` or `.editor` files, `Z3-V1.04` links `.graal`, `.zelda` or `.editor` | [test] (client-internals/decomp-findings-2026-10-25-j/02-links-and-arrivals.md#destination-extensions) |
| verses | every `Z3-V1.04` record carries the verse line, most with all three verses empty; no `Z3-V1.03` record has one | [test] (client-internals/decomp-findings-2026-10-25-j/01-record-shapes.md#computers-baddies) |
| a GR-V1 reader on Z3-V1 | integer link parsing drops 124 decimal links, a computer line end left in the stream shifts every later record, and a negative arrival is taken as a literal coordinate | [test] (client-internals/decomp-findings-2026-10-25-j/05-old-reader-failures.md) |
| sample | the rules were checked against 139 distinct real files | [test] (formats/level-binary.md#z3-v1-differences) ; [test] (client-internals/decomp-findings-2026-10-25-j/format-stats.tsv); [test] (client-internals/decomp-findings-2026-10-25-j/04-loader-rules-compared.md) |

**Settled question, formerly E#602: code width of `Z3-V1` boards.** How many bits a board code uses in `Z3-V1.02` was disputed between the server source and the client readers; a check of every client's magic list settled why both are right [bin] (client-internals/static-reads-appendix-e-2026-11-20.md#z3-v102-in-the-graal-clients-e602).

| Part | Discussion | Source |
| --- | --- | --- |
| Before | Claim A: `.02` uses 11-bit codes, `.03` and `.04` use 12. Claim B: the 2.05 and 2.31 readers use 12 bits for both versions they handle. Best guess: both right, since no Graal client reads `.02` | [srv] (formats/level-binary.md#z3-v1-differences); [2.05][2.31] (formats/level-binary-client.md) |
| Settled | Every Windows client exe held from 1st Graal to 6.00r4 lists only `Z3-V1.03` and `Z3-V1.04`; none holds `Z3-V1.02` | [bin] (client-internals/static-reads-appendix-e-2026-11-20.md#z3-v102-in-the-graal-clients-e602) |
| Verdict | Verified: no Graal client reads `.02`, so the 12-bit readers never meet an 11-bit board | [bin] (client-internals/static-reads-appendix-e-2026-11-20.md#z3-v102-in-the-graal-clients-e602) |
| Left over | The 11-bit width rests on the server source alone; a real `.02` file decoded both ways would confirm it | [inf] (docs/book/04-where-the-notes-disagree.md#how-many-bits-a-z3-code-uses) |

## 3.1.2 GR-V1 (.graal)

### 3.1.2.0 Layout

A Graal binary level keeps the Zelda layout and adds sections at the end. The table lists the sections in file order, with the revisions that carry each one [srv] (formats/level-binary.md#layout).

| Order | Section | Shape | Revisions | Source |
| --- | --- | --- | --- | --- |
| 1 | magic | `char[8]`: `GR-V1.00` to `GR-V1.04` | all | [srv] (formats/level-binary.md#layout); [2.31] (formats/level-binary-client.md#gr-v104-231) |
| 2 | board | bit stream until 4096 tiles are produced (→ §3.1.2.1) | all | [srv][2.05] (formats/level-binary.md#board-bit-stream) |
| 3 | links | text lines until `#` or an empty line | all | [srv][2.05] (formats/level-binary-client.md#section-rules-in-the-client-reader-205) |
| 4 | baddies | 3-byte records, each followed by a verse line, until `FF FF FF` | all | [srv][2.05] (formats/level-binary-client.md#section-rules-in-the-client-reader-205) |
| 5 | NPCs | text lines until `#` or an empty line | `GR-V1.00` and later | [srv][2.05] (formats/level-binary-client.md#section-rules-in-the-client-reader-205) |
| 6 | chests | text lines until `#` | `GR-V1.01` and later | [srv][2.05] (formats/level-binary-client.md#section-rules-in-the-client-reader-205) |
| 7 | signs | everything left (2.05); up to the first empty line (2.31) | all | [2.05][2.31] (formats/level-binary-client.md#agreement-with-level-binarymd) |
| 8 | heights | empty line, then a `HEIGHTS` block (→ §3.1.2.7) | `GR-V1.04`; accepted after any magic by 2.31 | [2.31] (formats/level-binary-client.md#gr-v104-231) |

The board is a packed bit stream with run-length codes, not a 64×64 array of 2-byte tiles; only `.nw` text and the wire board form store one 16-bit value per tile [srv] (formats/level-binary.md#correction).

### 3.1.2.1 Board bit stream

The board is 64 × 64 tile ids packed as a bit stream with run-length codes. The rules below give how to unpack it, from the bit order through to the run codes [srv] (formats/level-binary.md#board-bit-stream).

| Rule | Detail | Source |
| --- | --- | --- |
| bit order | bytes are appended to a little-endian bit buffer; each code is the bottom `width` bits | [srv] (formats/level-binary.md#board-bit-stream) |
| flag bit | the top bit of the code: `0x800` at 12 bits, `0x1000` at 13 bits | [srv] (formats/level-binary.md#board-bit-stream) |
| flag clear | the code is a tile id | [srv] (formats/level-binary.md#board-bit-stream) |
| flag set | a control code: `count = code & 0xFF`; if `code & 0x100` is set the next run is a double run | [srv] (formats/level-binary.md#board-bit-stream) |
| default count | `count = 1`: the next tile is written once | [srv] (formats/level-binary.md#board-bit-stream) |
| single run | the next tile is written `count` times, then `count` resets to 1 | [srv] (formats/level-binary.md#board-bit-stream) |
| double run | two tiles A and B are read and `A B` is written `count` times (`{double 4} 5 6` → `5 6 5 6 5 6 5 6`), then the count resets | [srv] (formats/level-binary.md#board-bit-stream) |
| fill order | tiles fill `board[x + 64*y]` row by row, layer 0 only, until 4096 tiles are produced | [srv] (formats/level-binary.md#board-bit-stream) |
| double flag | the Java Zelda Online reader keeps the double flag until a double run completes, the GR-V1 reader clears it at the next control code; no real file shows a difference (0 of 663) | [test] (client-internals/decomp-findings-2026-10-25-j/04-loader-rules-compared.md) |
| tile range | a 12-bit file cannot address tiles ≥ 2048, because the flag takes the top bit; that is why 1.02 widened the code to 13 bits for the 4096-tile `pics1` | [inf] (formats/level-binary.md#board-bit-stream) |

Code width per magic:

| Magic | Width | Source |
| --- | --- | --- |
| `Z3-V1.02` | 11 | [srv] (formats/level-binary.md#board-bit-stream) |
| `Z3-V1.03`, `Z3-V1.04` | 12 | [srv][2.05] (formats/level-binary.md#board-bit-stream) |
| `GR-V1.00`, `GR-V1.01` | 12 | [srv][2.05] (formats/level-binary.md#board-bit-stream) |
| `GR-V1.02`, `GR-V1.03` | 13; the 2.05 loader compares the magic against 1.02 and 1.03 to pick it | [srv][2.05] (formats/level-binary.md#board-bit-stream) |
| `GR-V1.04` | 13 | [2.31] (formats/level-binary-client.md#agreement-with-level-binarymd) |

### 3.1.2.2 Board writer (2.05)

The 2.05 writer walks the 4096 tiles in order and picks one case at each position [2.05] (formats/level-binary-client.md#board-writer-205):

| Case | Codes emitted | Source |
| --- | --- | --- |
| the next tile equals this one | `0x1000 \| n`, then the tile; `n` counts 2 to 64 equal tiles | [2.05] (formats/level-binary-client.md#board-writer-205); [2.05] (formats/level-binary.md#open) |
| tiles `i, i+1` equal `i+2, i+3` (pattern AB AB) | `0x1100 \| n`, then A, then B; `n` counts up to 64 pairs | [2.05] (formats/level-binary-client.md#board-writer-205) |
| otherwise | the tile, `& 0xFFF` | [2.05] (formats/level-binary-client.md#board-writer-205) |
| packing | 13 bits per code, least significant bit first; the last partial byte is flushed | [2.05] (formats/level-binary-client.md#board-writer-205) |
| check | `write_board` in `tools/file-formats/gwebl.py` follows these rules and re-encodes 144 cached levels and 13 tutorial levels byte for byte | [test] (formats/level-binary-client.md) |
| full runs | single runs of exactly 64 occur in the embedded tutorial levels | [2.05] (formats/level-binary.md#open) |

### 3.1.2.3 Links

Each link is one text line. The rules below give its fields and how a name with spaces, a missing target and a relative arrival point are handled [srv] (formats/level-binary.md#records).

| Rule | Detail | Source |
| --- | --- | --- |
| line | `dest x y w h newx newy` | [srv] (formats/level-binary.md#records) |
| spaces | the level name may contain spaces; the tokens before the last six are rejoined into `dest` | [srv] (formats/level-binary.md#records) |
| missing level | a link to a level that does not exist is dropped | [srv] (formats/level-binary.md#records) |
| arrival | `newx` and `newy` may be `playerx` or `playery`, optionally followed by a signed number (`playery+10`) | [srv] (formats/level-binary.md#records) |
| arrival in the corpus | of 18,710 arrival fields: 12,035 plain numbers (integers and half tiles), 6,652 bare `playerx`/`playery`, 21 keyword plus signed offset (`playerx-15`, `playery-1.5`) in 14 levels, 2 stray words; whether a client evaluates the offset is open. Destinations end `.graal` 9,203 times, `.nw` 140, `.enigma` 10 and with no extension 2 | [test] (client-internals/decomp-findings-2026-10-25-f/02-link-arrival-expressions.md) |
| terminator | a line `#` or an empty line | [srv][2.05] (formats/level-binary.md#layout) |
| negative arrival | 805 of 5381 distinct GR-V1 links in the old builds have a negative arrival; that 2.x reads it as "keep the player's coordinate", as Z3-V1 does, is inferred | [test][inf] (client-internals/decomp-findings-2026-10-25-j/02-links-and-arrivals.md#negative-arrivals) |

How the client resolves an arrival expression is in → §4.

### 3.1.2.4 Baddies

Each baddy is three raw bytes and a line of verses. The rules below give the record, why its line end needs care, and how the list ends [srv] (formats/level-binary.md#records).

| Rule | Detail | Source |
| --- | --- | --- |
| record | `i8 x, i8 y, i8 type`, then a `\n`-terminated verse line | [srv] (formats/level-binary.md#records) |
| verse line | three verses separated by `\`: sight, hurt, attack | [srv] (formats/level-binary.md#records) |
| line end | the client reads up to a `\n` that comes after at least 3 bytes, so the binary bytes may contain `0x0A` | [2.05] (formats/level-binary-client.md#section-rules-in-the-client-reader-205) |
| terminator | `FF FF FF` followed by an empty line; the client stops at a record whose first byte is ≥ `0x80` | [srv] (formats/level-binary.md#records); [2.05] (formats/level-binary-client.md#section-rules-in-the-client-reader-205) |
| x of 0 | a valid baddy; real levels have them; a reader that stops at x = 0 loses them and reads the rest of the baddy bytes as NPC lines | [test] (formats/grv1-decoder/README.md); [test] (client-internals/decomp-findings-2026-10-25-f/03-baddy-terminator.md) |
| corpus | 902 baddies in 99 of 3113 levels; types 0 to 9 all occur | [test] (client-internals/decomp-findings-2026-10-25-f/03-baddy-terminator.md); [test] (client-internals/decomp-findings-2026-10-25-f/corpus-stats.tsv) |
| short record | the reference decoder also ends the section at a record shorter than 3 bytes | [test] (formats/grv1-decoder/README.md) |

### 3.1.2.5 NPCs and chests

NPCs and chests are short records. The table gives the fields of each in order [srv] (formats/level-binary.md#records).

| Record | Shape | Source |
| --- | --- | --- |
| NPC | `GCHAR x, GCHAR y, image#script`; the script uses `0xA7` for a newline; an empty image is a script-only NPC | [srv] (formats/level-binary.md#records) |
| chest | `GCHAR x, GCHAR y, GCHAR item, GCHAR signindex` | [srv] (formats/level-binary.md#records) |

Coordinates in these records are whole tiles (GCHAR), not half-tiles [srv] (formats/level-binary.md#records). 2.05 reads them the same way, and parses a link's x, y, width and height as numbers rounded to a whole tile, so a link box of `43.5` loads as 44; 4.04r2 keeps link boxes fractional (→ §3.1.2.5) [bin] (client-internals/static-reads-appendix-e-2026-11-20-c.md#whole-tiles-and-fractions-in-205-binary-level-records-e603). NPC bytes are single bytes and can lie outside 0 to 63, as 165 NPCs in the corpus do. A level with no chests still ends the section with a bare `#`. Chest items 0 to 11, 16, 17, 19 and 24 occur, plus one 78, outside the 25-name table; 343 of 375 chests have sign index −1, which is "no sign" [test] (client-internals/decomp-findings-2026-10-25-f/01-section-shapes.md); [test] (client-internals/decomp-findings-2026-10-25-f/04-sign-and-chest-details.md). The chest item index table is in → §8.

**Settled question, formerly E#603: Whole tiles and fractions in level records, settled for 2.05 and 4.04r2.** Which binary level-record fields hold whole tiles and which take fractions was disputed; a static read of the 2.05 reader, beside the earlier 4.04r2 read, settled it for both builds [bin] (client-internals/static-reads-appendix-e-2026-11-20-c.md#whole-tiles-and-fractions-in-205-binary-level-records-e603).

| Part | Discussion | Source |
| --- | --- | --- |
| Before | Claim A: coordinates are whole tiles. Claim B: link numbers can be halves such as `43.5`. Best guess: link boxes fractional, every other position whole | [srv] (formats/level-binary.md#records); [srv] (formats/level-binary.md#z3-v1-differences); [inf] (client-internals/windows-404r2-500r7-static-2026-11-09.md#404r2-binary-level-records) |
| Settled | 2.05 parses a link's x, y, width and height as numbers and rounds each to a whole tile; arrivals stay text expressions; baddy (raw byte), NPC, chest and sign (byte − 32) positions are whole. 4.04r2 keeps link boxes as floating point and the other positions whole | [bin] (client-internals/static-reads-appendix-e-2026-11-20-c.md#whole-tiles-and-fractions-in-205-binary-level-records-e603); [bin][file] (client-internals/windows-404r2-500r7-static-2026-11-09.md#404r2-binary-level-records) |
| Verdict | Build-dependent: the best guess holds for 4.04r2; in 2.05 a fractional link box is rounded, so both claims are right for different builds | [bin] (client-internals/static-reads-appendix-e-2026-11-20-c.md#whole-tiles-and-fractions-in-205-binary-level-records-e603) |
| Left over | 2.22 and 2.31, which were not read for this field | [inf] (client-internals/static-reads-appendix-e-2026-11-20-c.md#whole-tiles-and-fractions-in-205-binary-level-records-e603) |

### 3.1.2.6 Signs

Signs are stored in the sign alphabet, not in plain text. The rules below give the record, the alphabet, the line-break token and where the section ends in each build [srv] (formats/level-binary.md#records).

| Rule | Detail | Source |
| --- | --- | --- |
| record | `GCHAR x, GCHAR y`, then text in the sign alphabet | [srv] (formats/level-binary.md#records) |
| alphabet | the same as signs on the wire: `byte - 32` indexes the sign table (→ §3.6) | [2.05] (formats/level-binary-client.md#sign-text-in-files) |
| line break | the token `v*eUWf` + `0x80` decodes to `#K(13)` and a newline; it is the explicit line-break marker, not a space | [test] (formats/level-binary-client.md#sign-text-in-files) |
| end | the sign list stops at the first empty line, measured on 2.05 rev 2 and read for 2.31, where a `HEIGHTS` block can follow; the earlier reading that 2.05 reads to the end of the file was wrong (→ §3.1.2.6) | [2.05][2.31] (formats/level-binary-client.md#agreement-with-level-binarymd); [lab] (protocol/lab-appe-hostb-2026-11-20.md#sign-list-end-on-205-e604) |
| signs at (0,0) | common in real levels and hold dialogue text, so they are probably messages that NPC scripts show by index rather than signs on the map | [inf] (formats/level-binary-client.md#sign-text-in-files) ; [test] (client-internals/decomp-findings-2026-10-25-f/04-sign-and-chest-details.md) |
| no signs | a level with no signs ends after the chest `#`, with no empty line; in 3113 files nothing follows the signs | [test] (client-internals/decomp-findings-2026-10-25-f/01-section-shapes.md) |

**Settled question, formerly E#604: Where a binary sign list ends.** Where the sign list in a binary level ends when a `HEIGHTS` block may follow was open, with one read saying 2.05 reads to the end of the file; a 2.05 lab settled it [lab] (protocol/lab-appe-hostb-2026-11-20.md#sign-list-end-on-205-e604).

| Part | Discussion | Source |
| --- | --- | --- |
| Claims | A: 2.05 reads signs to the end of the file, and 2.31 stops at the first empty line. B: the sign section runs to an empty line or the end of the file | [2.05][2.31] (formats/level-binary-client.md#agreement-with-level-binarymd); [srv] (formats/level-binary.md#layout) |
| Settled | On 2.05 rev 2 a level with three signs shows all three; with an empty line after the first, or an empty line and a `HEIGHTS` line, only the first shows | [lab] (protocol/lab-appe-hostb-2026-11-20.md#sign-list-end-on-205-e604) |
| Verdict | Verified for 2.05: Claim B holds and Claim A is wrong about 2.05, which stops at the first empty line as 2.31 does | [lab] (protocol/lab-appe-hostb-2026-11-20.md#sign-list-end-on-205-e604) |
| Settled (2.31) | A 2.31 run of the same files keeps 1 sign of 3 after an empty line, with or without a `HEIGHTS` line, so the 2.05 and 2.31 readers agree | [lab] (protocol/lab-appe-hostb-2026-11-20b.md#where-a-binary-sign-list-ends-on-231-e604) |

### 3.1.2.7 GR-V1.04 height block

GR-V1.04 is GR-V1.03 plus an optional height map [2.31] (formats/level-binary-client.md#gr-v104-231).

```
<empty line>
HEIGHTS
h00,h01,…,h08
…                       9 lines of 9 comma-separated decimals
h80,h81,…,h88
HEIGHTSEND
```

| Rule | Detail | Source |
| --- | --- | --- |
| position | after the signs and one empty line | [2.31] (formats/level-binary-client.md#gr-v104-231) |
| reader | accepts the block after the signs whatever the magic says; matches `HEIGHTSEND` case-insensitively; keeps at most 9 rows of 9 values | [2.31] (formats/level-binary-client.md#gr-v104-231) |
| board | unchanged: 13 bits, the same run codes | [2.31] (formats/level-binary-client.md#gr-v104-231) |
| same overlay | the 9×9 grid is the `HEIGHTS` overlay that GLEVNW01 carries and TerrainGenerator writes (→ §3.1.3.5) | [2.31] (formats/level-binary-client.md#gr-v104-231) |
| meaning | a 9×9 grid fits the corners of an 8×8 grid of 8×8-tile cells on a 64×64 level | [inf] (formats/level-binary-client.md#gr-v104-231) |
| where | in 2.31, GR-V parsing appears only in the web-level cache code, the one place that client both writes and reads GR-V1.04 (→ §3.8) | [2.31] (formats/level-binary-client.md#gr-v104-231) |

### 3.1.2.8 Embedded tutorial levels (2.05)

The 2.05 executable carries the offline tutorial as 13 `RCDATA` resources, all plain `GR-V1.03` [2.05] (formats/level-binary-client.md#embedded-tutorial-levels-205):

| Resource | Level name | Source |
| --- | --- | --- |
| `TUTORIALA1` to `TUTORIALA4` | `tutorial_a-1.graal` to `tutorial_a-4.graal` | [2.05] (formats/level-binary-client.md#embedded-tutorial-levels-205) |
| `TUTORIALB1` to `TUTORIALB4` | `tutorial_b-1.graal` to `tutorial_b-4.graal` | [2.05] (formats/level-binary-client.md#embedded-tutorial-levels-205) |
| `TUTORIALB2H` | `tutorial_b-2_house.graal` | [2.05] (formats/level-binary-client.md#embedded-tutorial-levels-205) |
| `TUTORIALC1` to `TUTORIALC4` | `tutorial_c-1.graal` to `tutorial_c-4.graal` | [2.05] (formats/level-binary-client.md#embedded-tutorial-levels-205) |

2.05 carries its tutorial inside the executable. The rules below say when it opens those levels and how they fit together, and give the tool that pulls them out [2.05] (formats/level-binary-client.md#embedded-tutorial-levels-205).

| Rule | Detail | Source |
| --- | --- | --- |
| selection | when the client is not connected and the requested level name starts with `tutorial`, it opens the matching resource instead of a file on disk | [2.05] (formats/level-binary-client.md#embedded-tutorial-levels-205) |
| grid | the levels form a 3×4 grid joined by edge links; the B2 house, B4 and B2 hold all the NPCs, chests and signs | [test] (formats/level-binary-client.md#embedded-tutorial-levels-205) |
| 2.22 | 2.22 embeds 9 tutorial levels; all parse with the expected link grid, chest items and sign text | [test] (formats/grv1-decoder/README.md) |
| extraction | `tools/file-formats/extract_tutorials.py Graal.exe OUTDIR --json` writes the 13 `.graal` files and a parsed JSON for each | [src] (formats/level-binary-client.md#embedded-tutorial-levels-205) |

### 3.1.2.9 Reference decoder

`formats/grv1-decoder/grv1.py` decodes `GR-V1.00` to `GR-V1.04` and `Z3-V1.02` to `Z3-V1.04` with the rules above; NPC scripts have `0xA7` turned into newlines, and `#K(13)` is dropped from sign text [src] (formats/grv1-decoder/README.md).

### 3.1.2.10 Who stores the records in three 2.1 images

The shapes above stay. This row is only which image stores a baddy or a chest. It is a file reader, and it is not network acceptance [bin] (client-internals/v21-level-record-gate.md).

| Image | Baddy | Chest | Source |
| --- | --- | --- | --- |
| public 2.1.0.0 | stored, no flag test | stored for `GR-V1.01`, `GR-V1.02` and `GR-V1.03`, no flag test | [bin] (client-internals/v21-level-record-gate.md) |
| v22 | stored only when two flag bytes are both clear | the same two flags | [bin] (client-internals/v21-level-record-gate.md) |
| ver7, ver8, ver9, ver10 and ver13 | lines consumed, no record constructed | `GR-V1.01`–`GR-V1.03` lines consumed, no record constructed | [bin] (client-internals/v21-level-record-gate.md) |

In the selected public 2.1.0.0, ver7 and v22 readers, a fresh header comparison gates the binary chest section. `GR-V1.00` skips that section. The two v22 storage flags are Kingdoms mode and New World mode [bin] (client-internals/v21-level-record-gate.md).

### 3.1.2.11 GR-V1.05: one board per layer (5.00r7 and later)

`GR-V1.05` is the multi-layer form of the packed board. It is new in the Windows 5.00r7 engine: 4.20r8 already has tile layers in memory and on the wire (`PLO_BOARDLAYER`, 107, → §2.5) but not the file magic, and every later 5.x and 6.x engine keeps it [bin] (formats/gr-v105-500r7.md#which-build-adds-the-file-magic).

```
GR-V1.05                 8-byte magic
c  layer count           GCHAR (byte − 32); no pad follows
board × count            one 64 × 64 board per layer, 13-bit codes as in → §3.1.2.1
<the GR-V1.04 body>      links, baddies, NPCs, chests, signs, optional HEIGHTS (→ §3.1.2.7)
```

| Rule | Detail | Source |
| --- | --- | --- |
| writer | the stock engine writes `GR-V1.05` when the live level has more than one tile layer, `GR-V1.04` when it has a height map, `GR-V1.03` otherwise; the written count is clamped to at most 223 (`0xDF`) | [bin] (formats/gr-v105-500r7.md#writer-rule-500r7) |
| layout in the lab | stock 5.00r7 web-level cache bodies on a loopback lab match the layout: count bytes `0x22` and `0x23`, no pad; whether heights travel on that path stayed inconclusive | [lab] (formats/gr-v105-500r7-cache-lab.md#answers-q1q6) |
| empty upper cells | fresh layers above 0 start at the all-ones 16-bit value (−1 when read as signed) and layer 0 at 0; saving masks to 12 bits, so an empty upper cell is 4095 on disk and 4095 after loading; a tile read from a missing layer returns −1; no "skip if 4095" was found in the 5.00r7 code | [bin] (formats/gr-v105-empty-tiles-2026-11-16.md#stock-empty-markers-500r7) |
| empty cells on the wire | 4095 sent in a 107 draws as tileset cell 4095 (a dark tile), and `0xFFFF` draws as empty, so a server turns an on-disk 4095 on a layer above 0 into `0xFFFF` before it sends the layer | [lab][srv] (formats/gr-v105-fuzz-2026-11-19.md#what-this-settles) |
| heights on the wire | no heights message was seen for a `HEIGHTS` level of either 1.04 or 1.05; which message, if any, carries them is open | [lab][srv] (formats/gr-v105-fuzz-2026-11-19.md#what-this-settles) |
| older readers | the classic 2.x clients and the 2.22 `GraalEditor` do not know the magic | [bin] (formats/gr-v105-500r7.md#limits) |
| repaired-server positive serve | native Linux 6.03r7 receives full-board 107 layers with raw headers and little-endian cells: two-layer upper board has 64 cells of tile 332 and 4032 empty; an explicit hole changes this to 63 and 4033, with (30,30) empty. RLE adds a layer with 16 cells of tile 333 and 4080 empty. Painted regions and the hole are visible; the separate parser/HUD, Wine and physical-return follow-up is described below | [lab] (formats/gr-v105-native603-2026-11-21.md#delivered-layers); [lab] (formats/gr-v105-native603-2026-11-21.md#drawing-and-session-observations) |
| samples | historical standalone-file provenance remains open; decoded stock-produced cache bodies from authored levels and generated served fixtures do not settle that gate (→ §3.1.3.3) | [file] (formats/gr-v105-empty-tiles-2026-11-16.md#sample-hunt-limits) |

The rules below give how the clients draw an injected `PLO_BOARDLAYER` (107). They were measured with the probe proxy on loopback, a bomb-count canary after each message [lab] (formats/gr-v105-fuzz-2026-11-19.md#plo_boardlayer-107-on-the-client-lab).

| Rule | Builds | Detail | Source |
| --- | --- | --- | --- |
| who draws 107 | 4.20r8, 5.12, 5.24r4, 6.03r7 | all four; 107 itself dates from 4.11, only the file magic from 5.00r7 | [lab] (formats/gr-v105-fuzz-2026-11-19.md#plo_boardlayer-107-on-the-client-lab); [bin] (protocol/v4x-windows-403r3-411.md#server-messages-the-client-handles) |
| header | as above | five raw bytes: layer, x, y, w, h; a `GCHAR` (+32) header lands off the board and nothing shows | [lab] (formats/gr-v105-fuzz-2026-11-19.md#plo_boardlayer-107-on-the-client-lab) |
| tiles | as above | little-endian 16-bit, w × h of them; big-endian and `GSHORT` bodies draw the wrong tiles | [lab] (formats/gr-v105-fuzz-2026-11-19.md#plo_boardlayer-107-on-the-client-lab) |
| body length | as above | the client keeps only w × h cells and skips extra tiles; the next message still parses | [lab] (formats/gr-v105-fuzz-2026-11-19.md#plo_boardlayer-107-on-the-client-lab) |
| raw-data wrapper | as above | not needed unless the body holds a `0x0a` byte (layer 10, x 10, or a tile with that byte); wrapping it in `PLO_RAWDATA` (100) is always safe | [lab] (formats/gr-v105-fuzz-2026-11-19.md#plo_boardlayer-107-on-the-client-lab) |
| layers | as above | every layer 0 to 255 draws | [lab] (formats/gr-v105-fuzz-2026-11-19.md#plo_boardlayer-107-on-the-client-lab) |
| layered `PLO_BOARDMODIFY` (7) with a `GCHAR`(layer + 64) marker | as above | no crash and no reply; the canary lands | [lab] (formats/gr-v105-fuzz-2026-11-19.md#plo_boardlayer-107-on-the-client-lab) |
| robustness | as above | no 107 or 7 variant crashed a client or drew a reply; 5.24r4 under Wine blanked the board after the first 107, read as repaint noise | [lab] (formats/gr-v105-fuzz-2026-11-19.md#plo_boardlayer-107-on-the-client-lab) |
| caches | 5.x | in these runs the 5.x clients wrote no `GR-V1.05` web-level cache entry, only a script-cache `.code` file per level | [lab] (formats/gr-v105-fuzz-2026-11-19.md#other-results-lab) |

What the open-source lab server does with a `GR-V1.05` file is in → §5.6. Its layer-count and malformed-link source repairs have landed [srv] (formats/gr-v105-fuzz-2026-11-19.md#source-repair-reconciled-on-2026-11-21-srv). Native Linux 6.03r7 and Windows 5.12 under Wine now have positive parser/HUD canaries and physical bottom returns. The 5.24r4-labelled Wine served scores remain unclear; native-Windows behavior and walking ingress remain open [lab] (formats/gr-v105-served-canary-links-2026-11-21.md#remaining-gap).

## 3.1.3 GLEVNW01 (.nw)

### 3.1.3.1 File

The `.nw` level is plain text. The rules below give its general form and how it travels [srv] (formats/glevnw01.txt).

| Rule | Detail | Source |
| --- | --- | --- |
| form | line-oriented text; the first line is the signature `GLEVNW01` | [srv] (formats/glevnw01.txt) |
| editing | official notes say to edit it in an editor that does not wrap lines | [doc] (formats/glevnw01.txt) |
| transfer | servers send the same payload as for a binary `.graal`; only the on-disk form is larger | [srv] (formats/glevnw01.txt) |

### 3.1.3.2 BOARD

```
BOARD x y width layerindex tilesdata
```

| Rule | Detail | Source |
| --- | --- | --- |
| meaning | one horizontal run of `width` tiles on the background, starting at `(x, y)` | [srv] (formats/glevnw01.txt) |
| tilesdata | `width*2` characters; each tile is a 12-bit index into the tile list (`pics1.png`), two base64 characters, high 6 bits first | [srv] (formats/glevnw01.txt) |
| alphabet | `ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/`; `tile = index(left) << 6 \| index(right)` | [srv] (formats/glevnw01.txt) |
| examples | `AA` is tile 0, `AB` tile 1, `//` tile 4095 | [srv] (formats/glevnw01.txt) |
| trailing `=` | the client alphabet in the server's level code appends a `=`, which is not part of the 64-character alphabet | [srv] (formats/glevnw01.txt) |
| rejection | a line is ignored unless it has 6 tokens, the run stays inside x 0 to 63, and `tilesdata` has at least `width*2` characters | [srv] (formats/glevnw01.txt) |
| storage | the tile goes to `levelTiles[x + y*64]`; `layerindex` is parsed and not used | [srv] (formats/glevnw01.txt) |
| layers in real content | in two server backups (2002 and 2019, 1,608 `.nw` files), only three 2019 levels use layers 1 and 2 (141 `BOARD` rows); every other file uses layer 0 only. Neither backup holds a `GR-V1.05` file, so no on-disk sample of that format is known | [file] (server-notes/hubserver-037-and-delteria-2026-11-18.md#level-formats-no-gr-v105-sample) |

### 3.1.3.3 Other records

Apart from the board, a `.nw` level is a list of keyword records. The table gives each record's shape and the rules that a writer must keep [srv] (formats/glevnw01.txt).

| Record | Shape | Rules | Source |
| --- | --- | --- | --- |
| link | `LINK dest x y width height newx newy` | `dest`, `newx` and `newy` must not contain spaces | [srv] (formats/glevnw01.txt) |
| sign | `SIGN x y`, text lines, `SIGNEND` | the body may be empty | [srv] (formats/glevnw01.txt) |
| NPC | `NPC image x y`, script lines, `NPCEND` | `-` if the NPC has no image; x and y may be floating point | [srv] (formats/glevnw01.txt) |
| baddy | `BADDY x y type`, verse lines, `BADDYEND` | type is a name or 0 to 9; verses may be shortened, but `BADDYEND` is required | [srv] (formats/glevnw01.txt) |
| chest | `CHEST x y item signindex` | item is a name or 0 to 24, resolved by the server's item table; an unknown item drops the chest | [srv] (formats/glevnw01.txt) |

### 3.1.3.4 GSERVL01

The 3.x clients know a second text signature. The rules below say what it is, which parser reads it and which keywords it adds [bin] (protocol/v3x-clients.md#file-formats).

| Rule | Detail | Source |
| --- | --- | --- |
| magic | `GSERVL01`, a second text-level signature known to the 3.x clients | [bin] (protocol/v3x-clients.md#file-formats) |
| parser | read by the same parser as GLEVNW01 | [bin] (protocol/v3x-clients.md#file-formats) |
| keywords | `BOARD`, `LINK`, `CHEST`, `SIGN`, `NPC`…`NPCEND`, `BADDY`…`BADDYEND`, `HEIGHTS`…`HEIGHTSEND`, and `REPLACENPCS`…`REPLACENPCSEND`, which the client skips | [bin] (protocol/v3x-clients.md#file-formats) |
| later builds | 4.x lists it among the magics it knows, as in 3.x | [bin] (protocol/v4x-clients.md) |

### 3.1.3.5 Other writers of the same keywords

Three tools write level text, and only two of them produce what the loader accepts [GE] (formats/glevnw01.txt):

| Writer | Output | Source |
| --- | --- | --- |
| GraalEditor | opens `*.graal` and `*.nw` with one filter and treats both as text; does not require the signature; `BOARD 0` is the tile layer as 64 lines of 64 decimal tile indices, not a base64 run; heights are a separate overlay, not a second `BOARD`; keywords `LINK`, `SIGN`, `CHEST`, `NPC`, `BADDY`, `LEVELNAMES` with fields in the order the dialogs collect them | [GE] (formats/glevnw01.txt) |
| GraalEditor compatibility | the decimal `BOARD 0` text is not what the loader accepts; it must be rewritten as GLEVNW01 base64 runs before it loads, and a client `.nw` is not a decimal grid | [GE] (formats/glevnw01.txt) |
| TerrainGenerator | GLEVNW01 with 64 rows of tile 0 (each row `64 <y>` and 128 `A`), a `HEIGHTS` block of nine lines of nine numbers closed by `HEIGHTSEND`, then a `LINK` on each edge that has a neighbour; no NPC section | [bin] (formats/glevnw01.txt) |
| DungeonGenerator | GLEVNW01 with base64 `BOARD` runs for 64 by 64 tiles, edge `LINK` lines and `NPC` blocks; stamp id 0 is replaced by a 4 by 4 ground fill before the board is stored, and stamp id 1 is a hole and is not written | [bin] (formats/glevnw01.txt) |

The tools themselves are in → §11.

A separate original native Linux 6.03r7 run added a parser/HUD canary after the generated two-layer, explicit-hole and RLE serves: reset bomb-count property 5 to 1, then separately inject PLO 9 with 99. All three served regions matched the 99 reference; the before frames scored lost and returns scored landed. The private scorer port used the existing canary.py grayscale distance rule; original Python/Pillow execution was not successful. Down input then produced client 30 and server 6 hub transitions through each bottom return link. Ingress remained chat warp; this is not bomb use, bidirectional walking or Windows coverage [lab] (formats/gr-v105-served-canary-links-2026-11-21.md#independent-hudparser-canary); [lab] (formats/gr-v105-served-canary-links-2026-11-21.md#physical-return-through-advertised-links).

Windows 5.12 (G3D14097) repeated the three positive serves under Wine inside Debian. The translated bomb-count region used the same scorer rule: before frames lost, served and returned frames landed, and served regions matched the 99 reference. Physical one-direction bottom returns again paired client 30 with server 6; ingress stayed chat warp. Incomplete packet-107 hex logging supplies no new full-board histograms, and this is not a native-Windows run [lab] (formats/gr-v105-served-canary-links-2026-11-21.md#windows-512-under-wine).

The retained Windows 5.24r4-labelled client (G3D15010) under Wine drew the hub but had black or partial repaint after each positive serve. Served canaries all scored unclear: distances to 99/1 were 61.67/84.37 for two layers and RLE, and 34.38/57.08 for the hole. Returned hub canaries landed, and each physical bottom return paired client 30 with server 6. This demonstrates continued return traversal, not a served-canary pass, parser failure or full rendering acceptance [lab] (formats/gr-v105-served-canary-links-2026-11-21.md#retained-524r4-labelled-build-under-wine).

The reference fork has a conditional gmap height sender, packet 185, rather than a universal standalone GR-V1.05 height send. Its binary loader keeps exactly 81 parsed values only on the 1.05 path, and the runtime terrain/override and entry-cache gates remain separate. Prior 2.x receiver evidence does not establish exact 5.12/6.03r7 dispatch, original standalone serialization or rendering [srv][doc] (formats/height-transport-scope-2026-11-21.md#original-receivers-and-unresolved-mapping).
