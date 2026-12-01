# Tiledef type 4 (sheet line), 2.22

Date: 2026-11-16. Tracker: [#619](https://github.com/squirelworks/Graal_analysis/issues/619) (b). Tags: **[file][bin][2.22][doc]**.

Settles what can be measured without a live walk/draw run: how type **4** appears in install `tiledefs` lines, what the 2.22 loader stores, and how that relates to the already-published walk-kind switch. The draw and walk consumer was measured on a live 2.22 on 2026-11-19 ([below](#live-result-2026-11-19)).

## Line shape

Install and script forms agree on:

```text
image,prefix,type[,x,y]
```

The 2.22 file loader keeps a row when it has at least image, prefix and a numeric type. When more than four comma fields are present it also stores **x** then **y** as integers. **[bin]**

Vendor text for `addtiledef` only names type **0** (old Graal) and **1** (new order, “description later”). The separate command `addtiledef2` takes image, prefix, **x**, **y** and pastes a partial image onto the base sheet. **[doc]** (`newfeatures2001.txt` in the 2.22 tree)

## Walk kinds already known (not type 4)

The 2.05 tile-type tests (carried for 2.22 lists) pick a rule from the **tileset kind**:

| Kind | Rule |
| --- | --- |
| 0 | `arrays.dat` allow-lists |
| 1 or 2 | fixed id-range “new kind” grid |
| 5 | no board rule; NPC shapes only |

**Type 4 is not in that switch.** A sheet line with type 4 is therefore not explained by the published walk table alone. **[2.22]** (`client-internals/decomp-findings-2026-10-28-b/01-tile-type-tests.md`)

## What install files actually use

The 2.22 adventure tiledefs file keeps the default row `pics1.png,,0,0,0` and about seventeen prefixed overrides. Every override is **type 4**, with **x** in `{1344, 1536, 1728}` and **y** in `{0, 80}` (examples: `alienpics.png` @ 1728,0; `intreepics1.png` @ 1344,0; `zcpics1.png` @ 1536,80). Offline uses type **1** only (`picso.png,offlinetutorial,1,0,0`). **[file]**

`pics1.png` on the measured 2.22 tree is **2048×512**. Those x values are whole 16-pixel columns (84 / 96 / 108). **[file]** (`formats/tile-types-pics1-packing-2026-11-16.md`)

## Reading for implementers

| Fact | Status |
| --- | --- |
| Parser stores type and optional x,y | measured **[bin]** |
| Type 0 / 1 meanings in vendor `addtiledef` text | measured **[doc]** |
| Type 4 absent from walk-kind switch 0 / 1\|2 / 5 | measured **[2.22]** |
| Type 4 install rows carry large x (pixel) offsets | measured **[file]** |
| Type 4 is draw-only: it pastes the image into the tile sheet at pixel (x, y); walking follows the board's tile codes | measured **[lab]** (2026-11-19) |

Do not treat type 4 as bed-top collision type 4 (`arrays.dat` / tile-type byte 4). That is a different namespace. **[2.22]**

## Live result (2026-11-19)

Real 2.22 offline under Wine (virtual desktop, GDI renderer), F5 on a test level with
`tiledefsOffline` lines and a 2048 × 512 overlay image. Screenshots are kept privately.
**[lab]** ([run](../live-runs/open-issues-2026-11-19/README.md#8-619-tiledef-type-4-on-222))

- **The image has to be an 8-bit palette PNG.** A 24-bit PNG is ignored without a message:
  a type-4 line then changes nothing, and a type-0 line draws every tile black.
- **Type 0 and type 1** take the whole tile sheet from the image, each tile at its own sheet
  position.
- **Type 4 pastes the image into the tile sheet at pixel offset (x, y).** The stock sheet stays
  wherever the image does not reach.

  | Line offset | Where the image's first column lands |
  | --- | --- |
  | (256, 0) | sheet column 16, row 0 |
  | (512, 0) | sheet column 32, row 0 |
  | (256, 64) | sheet column 16, row 4 |
  | (264, 0) | column 16 stays stock; column 17 shows the right half of image column 0 and the left half of image column 1 |

  So x and y are **pixels**, not tile columns. The install rows only happen to use multiples
  of 16. A tile that straddles the image's left edge keeps its stock picture.
- **Walking follows the board's tile code, not the picture.** A row of rock tiles blocked the
  player at the same place with the stock sheet, with a type-4 overlay drawn over it, and with
  type 0. Grass stayed walkable in all three. Water was not tested on its own.

So type 4 behaves like the vendor `addtiledef2` (paste a partial image onto the base sheet)
and is not a walk kind.

## Selected definition-record and overlay paths

`[bin]` A later static follow-up compares selected Windows 2.05 rev 2 and 2.22 definition-record routines, guarded refresh paths and complete selected overlay-list consumers. The exact retained inputs and original instruction records are associated with `TILEDEF-RECORDS-205R2-222-20261129` in [the evidence index](../docs/evidence-index.tsv). No client execution occurred. This does not extend the earlier 2.22 lab to another input, image format or walk kind.

`[2.22][bin]` The selected registration binds `addtiledef2` and its stored `SSRR` description to a callback that supplies type 4, two numeric-derived offsets and a string pair to the common record routine. Complete expression parsing, numeric conversion and dispatch invocation are not re-established here. For 2.05 rev 2, the new comparison is confined to the selected record and consumer routines; its full command-name-to-executor and file-loader routes remain separate from the [existing command description](../npc-library/gs1-command-reference-205.md#commands).

`[2.05][2.22][bin]` In both selected record routines, a missing definition collection prevents insertion. An exact match of image, prefix, type and both offsets returns without changing the list or making the later refresh calls. Otherwise, an incoming type-4 record removes existing type-4 records only when both prefix and offsets match. Other offsets for that prefix can coexist; a non-type-4 record at the same prefix is not removed by that type-4 branch. The new record is appended and guarded refresh processing is requested. This is not an exception-safe or successful image/file-output guarantee.

`[2.05][2.22][bin]` The selected consumers admit type-4 records with an empty prefix or a prefix matching the start of the supplied, normalized name. They reconcile desired records with offset-bearing overlay objects and pass the stored image name to an image/resource load method. The two stored offsets are copied into those overlay objects. Final image composition, successful loading and all side effects of normalization or virtual calls remain outside this reading.

The temporary desired-record selection differs at equal offset pairs:

- `[2.05][bin]` An already selected longer prefix suppresses an incoming shorter candidate. If the shorter candidate was selected first and a longer one arrives later, this pass does not remove that earlier shorter candidate before appending the longer one.
- `[2.22][bin]` An already selected longer prefix likewise suppresses a shorter candidate. This pass also explicitly removes earlier selected shorter candidates when a longer candidate arrives at those offsets.

`[bin]` That comparison concerns temporary candidate-list contents. It does not establish visible precedence, a rendering defect, runtime ordering, complete cache equivalence or collision/water behavior. The named 2.22 callback and the two selected record-to-overlay paths are separate from a full census of readers, callers and walk-state writers.

## Selected source-rectangle drawing path

`[2.05][2.22][bin]` Further selected static reads follow those overlay objects into the ordinary tile-drawing path in each exact input. A candidate must cover the whole requested 16-by-16 source cell. The selector keeps the first admitted candidate unless a later candidate has both strictly smaller extents; equality, smaller area alone or just one smaller dimension is insufficient. This selection is separate from the temporary prefix-candidate pass described above.

`[2.05][2.22][bin]` When a candidate is selected, its image replaces the base source image and its stored offsets are subtracted from the caller's source coordinates. The selected ordinary tile caller passes those adjusted coordinates and a 16-by-16 extent to a guarded graphics wrapper. The wrapper constructs the source rectangle from the coordinates and extents, then forwards it through a backend-dependent drawing path. No match leaves the base source and coordinates unchanged.

`[bin]` These selected source paths establish a concrete coordinate consumer, not a new visible-output result. Resource and backend guards can prevent drawing. One selected 2.05 branch now has the [nominal surface-call binding](#selected-205-rev-2-surface-call-branch) below. Other drawing branches, the 2.22 API path, successful output, extent-field units, partial-edge handling across other paths and water/walk behavior remain open. The earlier 2.22 lab remains the separate evidence for its tested pixel offsets and rock/grass behavior; no equivalent 2.05 runtime result is claimed.

## Selected 2.05 rev 2 surface-call branch

`[2.05][bin]` A later exact-input static read follows one of the previously described drawing-wrapper branches into its surface calls. Type metadata associated with the temporary interface locals names the original `IDirectDrawSurface` and carries its matching identifier. The selected argument shapes and method order match `Blt`, `BltFast` and `GetClipper` in the [pinned Microsoft declaration](https://github.com/microsoft/win32metadata/blob/b07213e28bcc48221c155024f9c5e0e1a92c6497/generation/WinSDK/RecompiledIdlHeaders/um/ddraw.h). That declaration supplies nominal API names, not evidence of a running interface object or the SDK used to build this input. Records are associated with `WIN205R2-OVERLAY-SURFACE-20261201`.

`[2.05][bin]` The selected `Blt` helper passes destination and source rectangles, the source interface, flags and an effects pointer. The `BltFast` helper instead passes destination coordinates, the source interface and source rectangle with flags. Resource checks and the asserting interface getter can prevent these calls. Each method result goes through a helper that stores it in the receiver and can invoke an unread virtual notification before the later stored-field tests. Those tests therefore must not be treated as guaranteed observations of an unmodified API result or successful drawing.

`[2.05][bin][doc]` In the enclosing selected path, a nonzero receiver byte chooses `Blt`; zero chooses `BltFast`. After the fast helper, the stored-result field is compared with `DDERR_BLTFASTCANTCLIP`, as defined by that declaration. The matching branch requests `GetClipper` without testing that call's returned status. A nonnull output pointer sets the receiver byte to one. After that call returns normally, the `Blt` attempt follows both pointer cases; only the byte store depends on the pointer. Other writers, initialization and reset policy for this byte remain untraced.

`[bin][inf]` This binds selected nominal interface calls and stored-state branches. Runtime interface producers, notification effects, other flags and drawing-wrapper branches, full clipping/backend implementation, successful output and the corresponding 2.22 API path remain open. The earlier 2.22 lab is still the separate evidence for its tested pixel offsets and rock/grass behavior. G233 remains partial; no client or graphics experiment was run for this follow-up.
## Open

- [x] ~~End-to-end draw path for a type-4 prefix (blit at x,y vs full-sheet replace).~~ Blit at pixel (x, y) over the stock sheet ([live result](#live-result-2026-11-19)). **[lab]**
- [x] ~~Whether `tiletype()` / wall tests on a type-4 sheet follow kind 0, kind 1/2, or fail closed.~~ The board's tile codes decide; the pasted picture does not ([live result](#live-result-2026-11-19)). **[lab]**
- [x] ~~Compare the selected 2.05 rev 2 and 2.22 definition-record and temporary overlay-candidate paths.~~ The bounded static comparison above preserves the different shorter-prefix removal paths; it does not extend the lab result.
- [x] ~~Bind the selected 2.05 rev 2 nominal surface calls and stored-result fallback.~~ [Finite branch](#selected-205-rev-2-surface-call-branch); runtime interface producers, other branches and successful output remain open.
- [ ] Water and other walk kinds under a type-4 overlay, and type-4 lines on builds other than 2.22.
