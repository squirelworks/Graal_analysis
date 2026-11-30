# Level conversion chain

One converter for the level generations, in this order:

`.zelda` (Z3-V1) → `.graal` (GR-V1) → `.nw` (GLEVNW01) → `.gmap` (a grid of
level files) → a future `.seihai` package.

TextConvert (`../classic-tools/text-convert.md`) walks a folder and writes
GLEVNW01 from GR-V1. It does not read Z3-V1, it does not write a gmap, and it
has no package step. This tool is that chain, both directions, as far as each
format can carry the data.

```
python3 tools/level-convert/convert.py <src> <dst>
```

The suffix chooses the format. Exit status is 1 when the file is truncated
and 2 for any other refusal. Warnings go to stderr and the file is still
written when the loss is only a field the target cannot store.

Ordinary filesystem errors are also reported as `error:` with exit status 2,
so a failed output-directory creation or replacement is not classified as
truncated input. This handling belongs to the command-line boundary; callers
of the Python `convert()` API still receive its filesystem exceptions.
Binary levels are read with `formats/grv1-decoder/grv1.py`. A `.graal` board
is written with `tools/file-formats/gwebl.py` `write_board` (13-bit GR-V1.03).
Nothing here is a second board decoder. Tests are synthetic. No client
program is run.

## What is lossless

| Path | What survives |
| --- | --- |
| `.graal` ↔ `.nw` | 64×64 board (tile ids 0–4095), links (destination, box, `playerx` / `playery` / `playery+10` kept as written), signs, baddies with a numeric type, NPCs, chests whose item is one of the 25 names in `client-internals/level-editor-205.md`. |
| `.zelda` ↔ `.graal` ↔ `.nw` | The same board and links when every tile is 0–2047, plus signs and numeric baddies. A real Z3-V1 file has no NPC section and no chest section, so those lists stay empty. They are not invented. |
| `.nw` → `.seihai` → `.nw` | The GLEVNW01 bytes. |
| `.gmap` → `.seihai` → `.gmap` | The GRMAP001 bytes. |
| directory → `.gmap` → directory | Width, height, and each level's cell and name when representable by this tool's `grid.txt` rules below. Internal spaces are retained; filename edge whitespace is not preserved on grid re-import. The gmap does not contain the level bytes. |

`.zelda` output is `Z3-V1.04` (the verse line is how baddy text is stored).
`.graal` output is `GR-V1.03`, which is what the 2.05 and 2.22 editors write
for a non-`.nw` file.

### Authored board acceptance

The converter tests exercise `.nw` → `GR-V1.03` → `.nw` with a board containing
every tile ID from 0 through 4095 once, a full board of 4095, and alternating
2048/4095 tiles. They compare all 4096 cells after text loading, binary loading
and restored-text loading, and require no conversion warnings. The latter two
patterns exercise long single-value and paired-value runs through the actual
writer/decoder route. These are authored derived-tool controls, not native
client results, exhaustive board arrangements or evidence for other formats.
## What is lossy

- **Filename edge whitespace through `grid.txt`.** A directory-derived name
  with a leading space can survive quoted `.gmap` serialization but loses that
  space when the exported index is read again. Rebuilding may then fail to find
  the supplied level file. Use names without edge whitespace for a reversible
  directory-index route. This limitation does not apply to quoted `.gmap` to
  `.gmap` rewrites; the CSV and directory-index readers are separate paths.
- **NPCs and chests into `.zelda`.** Z3-V1 has no NPC section and no chest
  section. The tool says so and writes neither. A file named `.zelda` whose
  magic is actually `GR-V1` is read by the magic (`formats/level-binary.md`);
  saving it as `.zelda` then drops those sections.
- **Tiles above 2047 into `.zelda`.** Z3-V1 codes are 12-bit. Those tiles are
  stored as the low 11 bits, and a warning names the count. `.graal` and
  `.nw` keep ids 0–4095.
- **HEIGHTS.** A 9×9 overlay is read and written on `.nw`. `GR-V1.04` is
  read as `GR-V1.03` plus that block. Saving `.graal` still writes
  `GR-V1.03` and says the overlay was not written. `Z3-V1.02` is read with
  11-bit codes; saving `.zelda` still writes `Z3-V1.04`.
- **NPC coordinates that are not whole tiles.** `.nw` keeps `10.5`. GR-V1
  stores a byte (`x+32`), so the fraction is cut off.
- **Link destinations with spaces.** GR-V1 keeps them (every token before the
  last six). GLEVNW01 keeps one token and the link is not written.
- **Baddy type names.** The notes give the display names and say the script
  names run from `graysoldier` to `dragon`, not the ten tokens. A numeric
  type 0–9 round-trips. A name is kept on `.nw` and is not given a made-up
  byte on `.graal` or `.zelda`.
- **`#K(13)` typed as sign text.** `grv1.py` drops that escape. A newline is
  stored as the editor does (`#K(13)` plus the newline code) and comes back
  as a newline.

## A gmap is a directory

`formats/gmap.md` is the reader: `GRMAP001`, `WIDTH`, `HEIGHT`, `LEVELNAMES`
as quoted CSV, then `MAPIMG`, `MINIMAPIMG`, `NOAUTOMAPPING`, `LOADFULLMAP`,
`LOADATSTART`. Generator lines (`GENERATED`, `HEIGHTMAP`, …) are kept and
are not turned into cells. `GENERATED` is not expanded.

For `LEVELNAMES` and `LOADATSTART`, this converter preserves spaces inside
quoted names, doubled quotes and embedded commas. It trims whitespace outside
the quotes. Thus `" room.nw"`, `"room.nw "` and `"room.nw"` remain distinct
through a converter rewrite. This is the derived tool's text-preservation
contract; it does not establish that a native client or server accepts those
file names, or how an operating system resolves them.
Named `HEIGHTS <level>` through `HEIGHTSEND` blocks are preserved as opaque
blocks alongside `HEIGHTMAP` and `RANDOMSEEDS`. Repeated names, block order and
numeric spelling are kept; surrounding line whitespace is canonicalized as for
the other extra blocks. An unterminated named block is a truncation error.
The converter does not validate native numeric grammar, grid sizes, level-name
binding or rendering: even a body line resembling a top-level setting remains
inside the block. These are derived-tool rules, not original-client rejection
rules. See [the scoped height note](../../formats/gmap-heights-404r2.md#derived-converter-preservation).

Build one from a directory. Either `grid.txt` (this tool's index, not a
client file):

```
WIDTH 2
HEIGHT 2
0 0 west.nw
1 0 east.nw
0 1 south.nw
```

or GraalLevelGen names `prefix_a-01.nw` (`tools/classic-tools/graal-level-gen.md`),
column letter then a 1-based row. Holes are empty cells. Reading a `.gmap`
writes `grid.txt` only. It does not create the level files, because the map
does not hold them.

In `grid.txt` placement lines, the first two whitespace-delimited fields are
x and y; the remainder is the filename, so `0 0 north room.nw` refers to one
file named `north room.nw`. Internal repeated spaces are preserved. Leading
and trailing line whitespace is still trimmed; this index does not add a
quoted-name escape syntax or promise preservation of filename edge whitespace.
These are the converter's own index rules, not a native client format.
The converter refuses a grid above 512 on a side. That is this tool's own
guard, not a client limit.

## File output staging

Single-file conversions stage their bytes in a uniquely created temporary
directory beside the destination, close the staged file, then replace the
destination. An existing sibling named `<destination>.tmp` is left alone.
Ordinary write/replacement errors clean up this conversion's staging directory;
the previous destination is retained when replacement fails. This does not
promise crash recovery, concurrent-writer coordination or fsync durability.
## The package

`SEIHAI-FORMAT.md`. **[inf]** A 2.22 client does not read it.
