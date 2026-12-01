<!-- manual: kind=reference status=draft -->
# 3.2 GRMAP001 and gmaps

A gmap is a grid of levels that the client walks across without a level warp. Its file is `GRMAP001` text. The 2.05-era text big map and minimap, which name a grid of levels for the map screen only, are a different format and are in → §3.2.4. How a client crosses a gmap edge on the wire is in → §4.10.

> Status: draft. The server reader and three tool writers are summarised; the 2.05 reader is read statically and may be dormant; how 2.17 and later clients lay out the gmap overview is unmeasured.

## 3.2.1 Three kinds of map

Three different mechanisms are called a map, and they do not mix. Each row names one, the file behind it, the server option that turns it on and what the player sees [srv] (client-internals/feature-specs/06-gmap-overworld.md#three-different-maps-do-not-mix).

| Kind | File | Server option | Effect | Source |
| --- | --- | --- | --- | --- |
| level links | none; links inside each level (→ §3.1.2.3) | none | walking into a link rectangle makes the client ask for a level warp | [srv] (client-internals/feature-specs/06-gmap-overworld.md#three-different-maps-do-not-mix) |
| server big map | `bigmap.txt`-style text grid | `maps =` | tells the server which levels are adjacent, so players see and chat across edges; the client does nothing special | [srv] (client-internals/feature-specs/06-gmap-overworld.md#three-different-maps-do-not-mix) |
| gmap | `GRMAP001` | `gmaps =` | the client walks continuously across level borders | [srv] (client-internals/feature-specs/06-gmap-overworld.md#three-different-maps-do-not-mix) |
| map-screen overlays | text grid and image | `bigmap =`, `minimap =` (four comma fields `text,image,x,y`) | the server sends the overlay settings at login to 2.1 and later clients; the notes warn that setting `bigmap` breaks gmaps | [srv] (client-internals/feature-specs/06-gmap-overworld.md#three-different-maps-do-not-mix) |

## 3.2.2 GRMAP001 as the server reads it

A `.gmap` file is a list of keyword lines. The table gives each key the server reads, with its arguments and meaning [srv] (formats/gmap.md#keys-read-by-gserver-srv).

| Key | Arguments | Meaning | Source |
| --- | --- | --- | --- |
| `GRMAP001` | none | signature, first line | [srv] (formats/gmap.md#keys-read-by-gserver-srv) |
| `WIDTH`, `HEIGHT` | n | grid size in levels | [srv] (formats/gmap.md#keys-read-by-gserver-srv) |
| `GENERATED` | one argument | read and stored; not used to rebuild names on the server side | [srv] (formats/gmap.md#keys-read-by-gserver-srv) |
| `LEVELNAMES` … `LEVELNAMESEND` | one grid row per line, quoted, comma-separated names | fills the grid row-major; names are lowercased for lookup | [srv] (formats/gmap.md#keys-read-by-gserver-srv) |
| `MAPIMG` | file | overview image | [srv] (formats/gmap.md#keys-read-by-gserver-srv) |
| `MINIMAPIMG` | file | minimap image | [srv] (formats/gmap.md#keys-read-by-gserver-srv) |
| `NOAUTOMAPPING` | none | flag | [srv] (formats/gmap.md#keys-read-by-gserver-srv) |
| `LOADFULLMAP` | none | flag: preload every level | [srv] (formats/gmap.md#keys-read-by-gserver-srv) |
| `LOADATSTART` … `LOADATSTARTEND` | name list | levels to preload | [srv] (formats/gmap.md#keys-read-by-gserver-srv) |

The rules below cover how those lines are split, how the world coordinates are formed, and how a client gets the file [srv] (formats/gmap.md#keys-read-by-gserver-srv).

| Rule | Detail | Source |
| --- | --- | --- |
| tokens | each line is split on whitespace after `\r` is stripped | [srv] (formats/gmap.md#keys-read-by-gserver-srv) |
| name rows | lines inside the `LEVELNAMES` block are parsed as quoted CSV | [srv] (formats/gmap.md#keys-read-by-gserver-srv) |
| coordinates | position in the world is `cell*64 + local`; local = global − 64 × cell | [cap] (client-internals/feature-specs/06-gmap-overworld.md#lab-capture-of-a-real-222-client-crossing-gmap-edges-2026-10-24-cap) |
| transfer | a client fetches the `.gmap` file itself as a file transfer when it does not have it | [cap] (client-internals/feature-specs/06-gmap-overworld.md#lab-capture-of-a-real-222-client-crossing-gmap-edges-2026-10-24-cap) |

## 3.2.3 GRMAP001 as the tools write it

Three writers emit the signature, each with a different set of keys; `GENERATED` does not mean the same thing in all three [bin] (formats/grmap001.txt).

| Writer | Keys in order | Level names | Source |
| --- | --- | --- | --- |
| DungeonGenerator (short form) | `GRMAP001`, `WIDTH`, `HEIGHT`, `GENERATED <bottom-right level name>`; no `LEVELNAMES` block | `LEVELSTART`, a column letter and a 1-based row; the grid is rebuilt from the last level's name in `GENERATED` | [bin] (formats/grmap001.txt) |
| TerrainGenerator (generator form) | `GRMAP001`, `WIDTH`, `HEIGHT`, `GENERATED 1`, `GENSEED`, `GENBASE`, `GENEVENBORDERS` (0 or 1), `GENHEIGHT`, `GENCHAOS`, `LEVHEIGHT`, `LEVCHAOS`, `MAPIMG <basename>.png`, one level name per row, `HEIGHTMAP` … `HEIGHTMAPEND`, `RANDOMSEEDS` … `RANDOMSEEDSEND` (one seed per level, when present) | basename, a column `A` then `AA`, a zero-padded row, and `.nw`; `GENERATED 1` is a flag here | [bin] (formats/grmap001.txt) |
| GraalLevelGen | `GRMAP001`, `WIDTH`, `HEIGHT`, then a `LEVELNAMES` list of quoted, comma-separated file names | as listed | [bin] (formats/grmap001.txt) |

The map tools write keys the server does not read. The rules below say what those keys hold and where the per-level heights go [bin] (formats/grmap001.txt).

| Rule | Detail | Source |
| --- | --- | --- |
| `MAPIMG` | the overview the client shows on the map list; the PNG TerrainGenerator saves from its preview dialog is a separate file | [bin] (formats/grmap001.txt) |
| `HEIGHTMAP` | the height field; a sibling `_heights.txt` holds the same numbers without the gmap wrapper | [bin] (formats/grmap001.txt) |
| per-level heights | each level file then carries a 9 by 9 `HEIGHTS` block (→ §3.1.2.7) | [bin] (formats/grmap001.txt) |

## 3.2.4 Client readers by build

Not every client reads a gmap the same way. Each row gives one build's reader and the map path it uses; rows marked unmeasured have only lab captures of the crossing [2.05] (formats/gmap.md#205).

| Build | Gmap reader | Map path in use | Source |
| --- | --- | --- | --- |
| 2.05 rev 2 | has the `GRMAP001` string, a reader that knows `WIDTH`, `HEIGHT`, `GENERATED`, `GENSEED`, `GENBASE`, `GENEVENBORDERS`, `GENHEIGHT`, `GENCHAOS`, `LEVHEIGHT`, `LEVCHAOS`, `MAPIMG`, `HEIGHTMAP` … `HEIGHTMAPEND`, `RANDOMSEEDS` … `RANDOMSEEDSEND` and `HEIGHTS`, and a map class; no static caller of the reader was found, so it may be dormant | the text big map and minimap below; no gmap warp handler and no gmap cell prop name | [2.05] (formats/gmap.md#205) |
| 2.22 | unmeasured | gmap crossing captured in the lab (→ §4.2.13) | [cap] (client-internals/feature-specs/06-gmap-overworld.md#lab-capture-of-a-real-222-client-crossing-gmap-edges-2026-10-24-cap) |
| 2.31 | unmeasured | gmap crossing captured in the lab (→ §4.2.13) | [cap] (client-internals/feature-specs/06-gmap-overworld.md#needs) |
| Windows 4.04r2 | separate coarse `HEIGHTMAP` and named per-level `HEIGHTS` branches; the latter normalizes a level filename, looks it up and stores samples in its height record with nine-by-nine capacity | no new rendering or server run; a separate Mac 4.04r2 file fixture contains one four-by-four coarse grid and nine named nine-by-nine grids | [bin][file] (formats/gmap-heights-404r2.md) |
| Mac shared v3, 4.04r2, 4.20r6, shared v5 | each native reader gates on `GRMAP001` and handles the commands in one fixed order; `HEIGHTMAP` stores rows 0 to height and columns 0 to width (both inclusive) with a width + 1 stride; named `HEIGHTS` uses only its first argument and stores up to nine rows of nine floats, still reading the block when the name is unknown | no client run; v5 moved its setup into an unopened helper | [bin] (formats/gmap-heights-mac-ppc.md#the-reader-in-all-four-builds) |
| Linux 2D engine library, 4.04r2 to 5.12 (one identical file) | the level-name grid only (`LEVELNAMES` … `LEVELNAMESEND`, `WIDTH`); no `HEIGHTMAP` or `HEIGHTS` section | token-level read; no client run | [bin] (formats/gmap-heights-by-component-2026-11-19.md) |
| 3D components: Windows `GraalEngine.dll` and `Graal3DEngine.dll` (4.20r8, 5.00r7), Linux 4.20r6 3D binary | level names, `HEIGHTMAP` and named `HEIGHTS` … `HEIGHTSEND` | token-level read; no client run | [bin] (formats/gmap-heights-by-component-2026-11-19.md) |
| 6.03r7 (engine merged into the client) | level names, `HEIGHTMAP`, `HEIGHTS` … `HEIGHTSEND`, plus the new `NOAUTOMAPPING` and `MINIMAPIMG` | token-level read; no client run | [bin] (formats/gmap-heights-by-component-2026-11-19.md) |

Reading `HEIGHTS` follows the engine component, not the version: the 3D-capable components and the merged 6.x client read it, and the plain 2D engine of the same era does not [bin] (formats/gmap-heights-by-component-2026-11-19.md).

In the three older Mac readers, `RANDOMSEEDS` stops columns below width but lets the row reach height, while the buffer holds only width × height integers. Retained assembly independently confirms those comparisons and four-byte stores with a width stride. Selected 4.04r2 caller/input alternatives and direct constructor stores are traced below; actual input limits and reused-buffer state remain open; this is not a confirmed defect or a safe-rejection policy. Shared v3 also has a candidate writer that emits `GWEBL001`, `GR-V1.03` or `GR-V1.04` and nine-by-nine `HEIGHTS` blocks into a `weblevels` cache path [bin][inf] (formats/gmap-heights-mac-ppc.md#the-reader-in-all-four-builds); [bin][inf] (formats/gmap-heights-mac-ppc.md#a-v3-height-writer)

A selected same-input Mac4.04r2 follow-up binds an existing/new receiver path to a reader call receiving that object and a stored string member, without separate dimension/extent scalars in that argument setup. Selected constructor instructions store one into each dimension and null into the seed-pointer field, cross-bound to the reader's dimension-product-times-four allocation; nested calls in the later constructor helper and other constructor callees prevent final-state or alias guarantees. Entry lookup returns a matching global collection candidate or null; gated cached input resets source position before materialization, otherwise an alternate adapter is selected. Positive list count/first-line comparison feed the existing header gate. The materializer clears destination array/count, constructs retained line items and increments count until an empty result plus cursor at or beyond logical end minus one exit condition; it is not a per-map row gate. The adapter clears similarly, checks a helper, prepares a source object then calls that materializer. Full constructor effects, comparison/path/encoding/ownership, physical source consistency, actual extent, reused-buffer state, changed dimensions, other builds and runtime remain open. This is fresh bounded static source, not client execution or a malformed-input experiment; G223 stays partial [bin][inf] (formats/gmap-heights-mac-ppc.md#selected-404r2-caller-and-input-paths).

The selected late constructor helper exits on either entry guard, otherwise searches a global collection through a gated lookup. A nonnegative result selects an association and derives quotient/remainder using a candidate-side stride; no association clears the pair. Under later guards it selects a collection slot, stores its pointer and passes index/zero to another helper, then can call an unread postprocessor and copy the pair into selected items before calling their helper. No direct dimension/seed-pointer store appears in that body, but nested effects remain unreviewed. Lookup/divisor domain, coordinate units, ownership, complete initialization and runtime remain open [bin][inf] (formats/gmap-heights-mac-ppc.md#selected-constructor-final-helper).

In the selected Mac4.04r2 named `HEIGHTS` path, a missing record is created with a null source link before its initializer clears the same 81 four-byte sample cells with imported memset (324 bytes). An existing record skips that initializer. With both source pointers nonnull, the helper instead performs a nine-by-nine single-precision copy: source index 8*i+520*j to destination i+9*j, with outer i and inner j from zero through eight; the described new-record caller takes the clear branch. This binds initial clearing and a finite helper branch, not final missing-cell defaults, source extent, ownership, physical units, other callers/builds or runtime acceptance. The seed-buffer question stays open [bin][inf] (formats/gmap-heights-mac-ppc.md#selected-404r2-heights-record-initialization).

For Windows 4.04r2's matching-level branch, storage is limited to nine rows and nine values per row with fixed nine-value strides. Fewer than 81 supplied values do not by themselves cause rejection; excess values are not stored by this branch. Missing-cell defaults and numeric-error handling remain unmeasured. [bin] (formats/gmap-heights-404r2.md#reader-support)

The derived level converter preserves named `HEIGHTS <level>` blocks through `HEIGHTSEND` as opaque bodies alongside coarse heights and random seeds. Authored parser/writer tests preserve repeated blocks and numeric spelling, isolate body text from top-level settings, and require a missing terminator to raise truncation. Line whitespace is canonicalized; these tool rules establish neither native numeric validation nor rendering, server handling or historical writer output [src][test] (formats/gmap-heights-404r2.md#derived-converter-preservation).

An earlier version of the gmap note said 2.05 had no `GRMAP001` string; that was wrong, and the build catalogue also lists it for 2.05 [2.05] (formats/gmap.md#205).

**Settled question, formerly E#606: Whether a gmap carries `HEIGHTS` blocks.** Whether gmaps hold per-level `HEIGHTS` blocks as well as the coarse `HEIGHTMAP`, beyond the builds already read, was open; a read of the gmap parser in each engine component settled it [bin] (formats/gmap-heights-by-component-2026-11-19.md).

| Part | Discussion | Source |
| --- | --- | --- |
| Before | Windows 4.04r2 and four Mac PowerPC builds read both forms; the best guess was that every 4.x and later gmap reader does | [bin][file] (formats/gmap-heights-404r2.md); [bin] (formats/gmap-heights-mac-ppc.md#the-reader-in-all-four-builds) |
| Settled | Support follows the engine component, not the version. The Linux 2D engine library, one identical file in 4.04r2 to 5.12, reads only the level-name grid and has no `HEIGHTMAP` or `HEIGHTS` section. The 3D components (Windows `GraalEngine.dll` and `Graal3DEngine.dll` in 4.20r8 and 5.00r7, the Linux 4.20r6 3D binary) and the merged 6.03r7 client read both. 6.03r7 also adds `NOAUTOMAPPING` and `MINIMAPIMG` | [bin] (formats/gmap-heights-by-component-2026-11-19.md) |
| Verdict | Verified at the token level: whether each parser has the section, not how each stores it. The best guess was wrong | [bin] (formats/gmap-heights-by-component-2026-11-19.md) |
| Left over | Rendering, server support and the salvage author's intent | [bin][file] (formats/gmap-heights-404r2.md#correction-and-limits) |

## 3.2.5 Text big map and minimap (2.05)

2.05 reads the big map and minimap as text grids; the GS1 commands `setmap` and `setminimap` load the same kind of file from a script [2.05] (formats/gmap.md#205-big-map-and-minimap-text-files-205).

| Map | File | Image | Built-in integers | Source |
| --- | --- | --- | --- | --- |
| big map | `bigmap.txt` | `map.png` | 10, 16, 1688, 1024 | [2.05] (formats/gmap.md#205-big-map-and-minimap-text-files-205) |
| minimap | `minimap.txt` | `map2.png` | 664, 896 | [2.05] (formats/gmap.md#205-big-map-and-minimap-text-files-205) |
| tutorial (offline) | `tutorialmap.txt` | `tutorialmap.png` | 3, 4, 192, 486 | [2.05] (formats/gmap.md#205-big-map-and-minimap-text-files-205) |

The older big map and minimap are text grids of level names. The rules below give how 2.05 reads them and the shape of the shipped file [2.05] (formats/gmap.md#205-big-map-and-minimap-text-files-205).

| Rule | Detail | Source |
| --- | --- | --- |
| lines | plain text, one map row per line, each parsed as a comma-separated list with quoting allowed | [2.05] (formats/gmap.md#205-big-map-and-minimap-text-files-205) |
| cells | each cell is normalised and appended to one flat list; a cell is a level file name, and `x` marks an empty cell | [2.05] (formats/gmap.md#205-big-map-and-minimap-text-files-205) |
| shape | the column count is the number of cells on the first line; the row count is total cells ÷ columns | [2.05] (formats/gmap.md#205-big-map-and-minimap-text-files-205) |
| shipped file | the shipped `bigmap.txt` is 20 columns × 21 rows of quoted level names | [file] (formats/gmap.md#205-big-map-and-minimap-text-files-205) |
| server-list override | an entry with more than the usual 8 fields replaces these: field 8 big-map file, 9 its image, 10 and 11 two integers, 12 minimap file, 13 its image, 14 and 15 two integers | [2.05] (formats/gmap.md#205-big-map-and-minimap-text-files-205) |
| integers | stored as points in the player object; probably image offsets or scale, which fits the defaults, but their use is not traced | [inf] (formats/gmap.md#205-big-map-and-minimap-text-files-205) |
| later builds | the server-pushed forms `PLO_BIGMAP` (171) and `PLO_MINIMAP` (172, for example `zodiacminimap.txt,zodiacworldminimap3.png,10,10`) replace this; they carry file names plus a default x,y for heads of players off the map | [srv] (formats/gmap.md#205); [srv] (client-internals/feature-specs/06-gmap-overworld.md#three-different-maps-do-not-mix) |

The server-list entry layout is in → §6.
