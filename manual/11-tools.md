<!-- manual: kind=reference status=draft -->
# 11 Tools and the formats they define

The official and community tools around Graal, covered for the files they read and write and the behaviour that bears on those files. The byte-level formats themselves are in Part III; the staff wire protocols are in → §7.

> Status: draft.

## 11.0 Tool map

The table maps each tool to its role, the files it defines or writes, and the section that describes it [2.22] (tools/level-editor/README.md#classic-graal-level-editor-notes-by-version).

| Tool | Role | Files it defines or writes | Section | Source |
| --- | --- | --- | --- | --- |
| Built-in level editor | editor inside each client up to 2.22 | GR-V1.03, GLEVNW01, GOBJSET01 sets, map images | → §11.6 | [2.22] (tools/level-editor/README.md#classic-graal-level-editor-notes-by-version) |
| GraalEditor | standalone level editor from 2.3 | GLEVNW01 with `HEIGHTS`, gmaps | → §11.1 | [GE] (tools/graaleditor-vs-205.md#lineage) |
| GraalShop | GANI editor | `GANI0001`, `GANI0002` | → §11.2 | [bin] (tools/graaleditor-vs-205.md#graalshop-the-gani-editor) |
| TerrainGenerator, DungeonGenerator, GraalLevelGen | world generators | GLEVNW01, GR-V1.03, GRMAP001, `bigmap.txt`, `GDUNG001` options | → §11.3 | [bin][doc] (tools/generators-222/README.md#graal-222-generators) |
| gif2mng | image converter | PNG, MNG | → §11.4 | [bin] (tools/gif2mng.md#gif2mng) |
| RemoteControl, NPC Control | staff clients | — (wire only) | → §11.5, → §7 | [bin] (recovered-drive-tools/ghidra-analysis/RemoteControl_classic/SUMMARY.md) |
| TextConvert, Character Designer, GChar, gserverstat and others | converters, offline editors, server-side helpers | GLEVNW01, `CHR:1.00`, HTML leaderboards | → §11.7 | [bin] (tools/classic-tools/README.md#classic-server-side-tools) |

## 11.1 GraalEditor

### 11.1.1 Lineage and package

The facts below give how the standalone editor came out of the client and what its package holds [GE][2.05] (tools/graaleditor-vs-205.md#lineage).

| Fact | Source |
| --- | --- |
| Up to 2.22 the editor is built into the client (F4, refused online); 2.31 has no editor forms, and its start screen has an Editor button that launches `GraalEditor.exe` from the game folder | [GE][2.05] (tools/graaleditor-vs-205.md#lineage) |
| GraalEditor 2.3.1.1 (2005) is the same `TAdventure` program with the online client removed: the 2.05 main form, tool forms, toolbar hints and even game-only strings remain | [GE] (tools/graaleditor-vs-205.md#lineage) |
| It keeps the whole game model and GS1 interpreter, so Play runs a level locally; it has no network client, list-server host or login token | [GE] (tools/graaleditor-vs-205.md#lineage) |
| The shipped copy is a Thinstall package (magic `0x82D0B188`); the Delphi image is recovered by running the stub decompressor and its block codec | [bin] (tools/graaleditor.md#packing) |
| Version resource: company `Linux Cyberjoueur`, file version 2.3.1.1, internal name `Graal editor`, product `GraalEditor` | [bin] (tools/graaleditor.md#packing) |
| The main form is `TAdventure`, the document `TAdventureLevel`, the unit `UAdventureEditor` | [GE] (tools/graaleditor.md#document-model) |
| `Greaditor.exe` (2001, in the New World beta folders) is a separate UPX-packed editor that was not unpacked | [bin] (tools/level-editor/version-deltas.md#1-the-standalone-editors-one-line-each) |

### 11.1.2 Files

The rules below give which level formats GraalEditor opens and how it saves [GE] (tools/graaleditor-vs-205.md#what-graaleditor-adds-over-205).

| Rule | Source |
| --- | --- |
| Open: GR-V1.00–1.03, Z3-V1.03/1.04 and GLEVNW01, with the filter `Graal levels (*.graal, *.nw)` | [GE] (tools/graaleditor-vs-205.md#what-graaleditor-adds-over-205) |
| Save: GLEVNW01 with a new `HEIGHTS` section; the GR-V1 writer strings are still present; "Level(s) saved" means several levels can be saved at once | [GE][inf] (tools/graaleditor-vs-205.md#what-graaleditor-adds-over-205) |
| The `BOARD 0` layer as GraalEditor writes it — base64 GLEVNW01 runs; all-zero rows omitted; settled → §11.1.2 | [bin] (tools/graaleditor-board-format-2026-11-16.md) |
| Heights are a `TLevelHeights` overlay per level, not a second board | [GE] (tools/graaleditor.md#document-model) |
| Sections read and written: `BOARD`, `LINK`, `SIGN`, `CHEST`, `NPC`, `BADDY`, `LEVELNAMES`, in the field order of the dialogs (→ §3.1.3) | [GE] (tools/graaleditor.md#document-model) |
| The editor stores no tile types; collision comes from the 4096-byte type table (→ §3.5.2) | [GE] (tools/graaleditor.md#collision) |
| gmaps are wired in: the `GRMAP001` reader plus `LEVELNAMES`, `MAPIMG`, `MINIMAPIMG`, `NOAUTOMAPPING` and the generator keys (→ §3.2); a `TEditorLevelCache` holds neighbours | [GE] (tools/graaleditor-vs-205.md#what-graaleditor-adds-over-205) |
| 2.05 already has a dormant `GRMAP001` reader with no caller | [2.05][inf] (tools/graaleditor-vs-205.md#what-graaleditor-adds-over-205) |
| Offline data: `offlinetutorial_*` (3×3) levels and `tiledefsOffline.txt` | [GE] (tools/graaleditor-vs-205.md#what-graaleditor-adds-over-205) |

**Settled question, formerly E#600: tile layer as GraalEditor writes it.** Whether GraalEditor writes `BOARD` as decimal tile indices or as base64 runs was open; the text writer settles it [bin] (tools/graaleditor-board-format-2026-11-16.md).

| Part | Discussion | Source |
| --- | --- | --- |
| Claim A (false) | GraalEditor 2.3.1.1 writes `BOARD 0` as 64 lines of 64 decimal tile indices | [bin] (tools/graaleditor-board-format-2026-11-16.md) |
| Claim B (holds) | The writer matches the 2.05 and 2.22 built-in base64 `BOARD` rows, emits GLEVNW01-style runs and skips all-zero rows | [bin][2.22] (tools/graaleditor-board-format-2026-11-16.md) |
| Left over | An optional file-level confirmation from a Save As `.nw` when a desktop is available | [lab] (tools/graaleditor-board-format-2026-11-16.md#open) |

### 11.1.3 Additions over the 2.05 built-in editor

GraalEditor adds features over the 2.05 built-in editor. Each row gives an area and what was added [GE] (tools/graaleditor-vs-205.md#what-graaleditor-adds-over-205).

| Area | GraalEditor | Source |
| --- | --- | --- |
| terrain | per-level height overlay, "Terrain Height Spot", "Show terrain grid" | [GE] (tools/graaleditor-vs-205.md#what-graaleditor-adds-over-205) |
| palette | a fourth mode, Predefined NPCs, with a parameter grid | [GE] (tools/graaleditor-vs-205.md#what-graaleditor-adds-over-205) |
| NPCs | one `TEditNPC` window with image, script, Test, Style and Find; scripts may carry `//#EDIT` and `//#COMMENTS` markers | [GE] (tools/graaleditor-vs-205.md#what-graaleditor-adds-over-205) |
| character NPC | the same fields on four tabs (Look, Movement, Attack, General) | [GE] (tools/graaleditor-vs-205.md#what-graaleditor-adds-over-205) |
| tiles | Export Tiles Array: the selection as one line of tile indices and as a script array | [GE] (tools/graaleditor-vs-205.md#what-graaleditor-adds-over-205) |
| view and log | Hide npcs, Show terrain grid, a log window | [GE] (tools/graaleditor-vs-205.md#what-graaleditor-adds-over-205) |
| sound | BASS, with the function set the 2.22 client imports | [GE] (tools/graaleditor-vs-205.md#what-graaleditor-adds-over-205) |
| integrity | the client self-check plus RSA/SHA-1 checks of `GraalEditor.sig` and `arrays2.sig`; live, the editor starts with no `GraalEditor.sig` and with a corrupted `arrays2.sig`, so the check does not gate start-up (→ §3.5.5) | [GE] (tools/graaleditor-vs-205.md#what-graaleditor-adds-over-205) |
| unchanged | the tile undo model, the link, sign, chest and baddy dialogs, GOBJSET01 sets, right-click copy, Generate map → `graalmap.png` | [GE] (tools/graaleditor-vs-205.md#what-graaleditor-adds-over-205) |

## 11.2 GraalShop

GraalShop is the period gani editor. The facts below say what it is and where its name comes from [bin] (tools/graaleditor-vs-205.md#graalshop-the-gani-editor).

| Fact | Source |
| --- | --- |
| `GraalShop.exe` 1.1.1.0 ("Gani Editor", 2006) and `GraalShop_old.exe` (2002) are Delphi programs with one main form, "Graal Shop - The Graal Animation Editor", and an Add sprite dialog; they edit `.gani` files only | [bin] (tools/graaleditor-vs-205.md#graalshop-the-gani-editor) |
| The name is a pun on Photoshop, not a store | [doc] (tools/graalshop.md#graalshop) |
| The model holds sprites with attachments (`ATTACHSPRITE`, `ATTACHSPRITE2`), frames of placements and sounds, and in movie mode actors and actor modifiers; undo and redo are a list of edit operations | [bin] (tools/graaleditor-vs-205.md#model) |
| Sprite mode (`GANI0001`): direction selector, sprite-definition grid, frame strip and canvas; play, add, delete, copy and insert frames, add sound, add, import or prune sprite definitions, reverse the animation, undo, redo, file actions; selected sprites can be moved, raised, lowered and keyed by x/y | [bin] (tools/graaleditor-vs-205.md#workflow) |
| Movie mode (`GANI0002`): a timeline of CHAR, SPRITE, SOUND and TEXT actors; TEXT has font, zoom, size, alignment, wordwrap and shading; CHAR has ani, dir, head, body, sword, shield, horse, colours, attr and param; options Automatic Gani Setting and Graal2002 ganis | [bin] (tools/graaleditor-vs-205.md#workflow) |
| Header fields are edited in a grid and written as `LOOP`, `BACKCOLOR`, `SETBACKTO`, `DEFAULTHEAD`, `DEFAULTBODY`, `DEFAULTPARAM`, `DEFAULTATTR`, the effect keys and `SCRIPT` … `SCRIPTEND` (→ §3.3.4) | [bin] (tools/graaleditor-vs-205.md#workflow) |
| The script block is copied, not run | [bin] (tools/graalshop.md#contract) |
| Preview uses DirectDraw 7 and plays `PLAYSOUND` steps through DirectSound; default art is `sprites.png`, `body.png`, `head0.png`, `shield1.png`, `ride.png`, `soundicon.png`; the Graal folder is found through `Graal.exe` and `FILENAMECACHE.txt`, and `pms`, `profiles` and `weblevels` are searched | [bin] (tools/graaleditor-vs-205.md#workflow) |
| `GraalShop_old` has sprite mode only: no `GANI0002`, `MOVIE`, `ACTOR`, `ATTACHSPRITE2` or `ROTATEEFFECT` | [bin] (tools/graaleditor-vs-205.md#workflow) |
| 2.05 plays only the sprite-mode subset (`SPRITE`, `ANI` … `ANIEND`, `WAIT`, `PLAYSOUND`, `LOOP`, `CONTINUOUS`, `SETBACKTO`, `SINGLEDIRECTION`, `COLOREFFECT`, `ZOOMEFFECT`), so movie-mode ganis and attachments from the 2006 GraalShop do not play there | [2.05] (tools/graaleditor-vs-205.md#how-this-compares-with-what-205-can-play) |
| The offline tile definition in the client tree is `picso.png,offlinetutorial,1,0,0` | [file] (tools/graalshop.md#contract) |

The movie-grammar note attributes its static read to a 2002-05-01 editor, while the comparison above describes the old 2002 editor as sprite-only and associates movie support with the 2006 editor. The exact inputs behind those attributions have not been reconciled (App. E#612). A shipped mobile movie does not identify its producing editor. [doc] (tools/graalshop.md#movie-mode-file-grammar); [doc] (tools/graaleditor-vs-205.md#workflow)

## 11.3 Generators

Three writers emit `GLEVNW01` and `GRMAP001`, each with a different key set; one writer's output is not a valid input for another's loader (the key sets are → §3.2.3) [bin] (tools/generators.md#generators).

### 11.3.1 Builds

Several level generators survive. Each row gives a program, its date and what it writes [bin] (tools/generators-222/README.md#graal-222-generators).

| Program | Date | Writes | Source |
| --- | --- | --- | --- |
| `TerrainGenerator.exe` | 2003-12-16 | `GRMAP001` generator form and GLEVNW01 levels of tile 0 with a 9×9 `HEIGHTS` block and edge links | [bin] (tools/generators-222/README.md#graal-222-generators) |
| `dungeongen.exe` and the Linux `dungeongen` | 2003-05-23 | GLEVNW01 levels from `GDUNG001` options, short `GRMAP001` | [bin] (tools/generators-222/README.md#graal-222-generators) |
| `GraalLevelGen_nw-gmap.exe` | 2003-03-07 | GLEVNW01 and a `LEVELNAMES` gmap; GR-V1.03 when the output name does not end in `.nw` | [bin] (tools/generators-222/README.md#not-reimplemented) |
| `GraalLevelGen_graal-txt.exe` | 2004-01-18 | GR-V1.03 levels and `bigmap.txt` | [bin] (tools/level-tools-gaps/README.md#graal-txt-and-nw-txt) |
| `GraalLevelGen_nw-txt.exe` | 2001-06-30 | GLEVNW01 levels and `bigmap.txt` | [bin] (tools/level-tools-gaps/README.md#graal-txt-and-nw-txt) |
| `GraalLevelGen.exe` | December 2000 | levels named `.graal` and `bigmap.txt`; the readme says New World format and not for 1.39 or older | [doc][bin] (tools/classic-tools/graal-level-gen.md#graallevelgen-december-2000) |
| `GraalLevelGenNW.exe` | 2001-10-08 | a New World levels tree from a map image, with calendar fields and per-level options such as whether warping is allowed | [bin] (recovered-drive-tools/ghidra-analysis/GraalLevelGenNW/SUMMARY.md) |

No generator imports a socket library; output stays in the chosen folder [bin] (tools/classic-tools/graal-level-gen.md#what-it-never-sends).

### 11.3.2 TerrainGenerator

The rules below give TerrainGenerator's options and how it builds the height field [doc][bin] (tools/generators-222/README.md#terrain).

| Rule | Source |
| --- | --- |
| Dialog fields: grid width and height, base, height, chaos, even borders, an islands preset (even borders, the rim kept at the base) and a seed | [doc][bin] (tools/generators-222/README.md#terrain) |
| The height field is plasma midpoint displacement | [bin] (tools/generators.md#terraingenerator) |
| gmap keys in order: `WIDTH`, `HEIGHT`, `GENERATED 1`, `GENSEED`, `GENBASE`, `GENEVENBORDERS`, `GENHEIGHT`, `GENCHAOS`, `LEVHEIGHT`, `LEVCHAOS`, `MAPIMG`, one level name per line, `HEIGHTMAP`, `RANDOMSEEDS` | [bin] (tools/generators-222/README.md#terrain) |
| Level names: world name, an `A`…`Z`/`AA` column, a zero-padded row, `.nw` | [bin] (tools/generators-222/README.md#terrain) |
| A level is 64 `BOARD` rows of tile 0, a `HEIGHTS` block of nine lines of nine numbers, and a `LINK` on each edge with a neighbour; no NPC section | [bin] (tools/generators-222/README.md#terrain) |
| Edge arrivals: west 61, east 0, north 61, south 0; the other axis is `playerx` or `playery` | [bin] (tools/generators-222/README.md#terrain) |

### 11.3.3 DungeonGenerator

The rules below give DungeonGenerator's options file and how it cuts a layout into levels [file] (tools/generators-222/README.md#dungeon).

| Rule | Source |
| --- | --- |
| `dungeonoptions.txt` starts with `GDUNG001`; a `LAYOUTFILE` of `X` (wall) and `.` (path) wins over `LAYOUTSTYLE` | [file] (tools/generators-222/README.md#dungeon) |
| Each layout cell is 8 tiles wide and 11 tall, cut into 64×64 levels named `LEVELSTART`, a column letter and a 1-based row (`cave_A1.nw`) | [doc][bin] (tools/generators-222/README.md#dungeon) |
| The gmap is three lines after the signature: `WIDTH`, `HEIGHT`, `GENERATED` with the bottom-right name | [bin] (tools/generators-222/README.md#dungeon) |
| Each level is one base64 `BOARD`, edge links and `NPC` blocks; stamp 0 becomes a 4×4 ground fill, stamp 1 is a hole and is not written | [bin] (tools/generators.md#dungeongenerator) |
| Place names for NPCs and 88-id `TILES` blocks: `path`; `walln`/`walls`/`wallw`/`walle` (one open side, wall opposite); `wallnw`/`wallne`/`wallsw`/`wallse` (one open diagonal); the `…2` corner forms (two adjacent open sides); `walld1` (open north and south) and `walld2` (open east and west); `wall` otherwise | [doc][file][bin] (tools/generators-222/README.md#dungeon) |
| `NPC` lines take `image`, `script`, `blocking`, `underplayer`, `dominant`, `chance` (1–100, `%` optional), `place`, `x`, `y`; false `blocking` adds `dontblock`, `underplayer` adds `drawunderplayer` | [bin] (tools/generators-222/README.md#dungeon) |
| `ADDTESTNPCS` adds one test NPC per level running `addtiledef`, `addtiledef2` and `loadmap` | [doc][bin] (tools/generators-222/README.md#dungeon) |
| `LAYOUTSYMMETRY` 1 none, 2 vertical mirror, 3 horizontal mirror, 4 both, 0 picks 1–4 from the seed; `DOUBLE 1` draws at half size and scales up; `LAYOUTORIENTATION` is stored | [doc][bin] (tools/generators-222/README.md#dungeon) |
| The random styles (maze, onion, spiral, rogue, snake, square spiral) come from the linked DungeonMaker 0.9 library, which reads `layouts/rooms*`, `layouts/stats*` and `layouts/constants`; its crawler steps are unmeasured | [bin][doc] (tools/level-tools-gaps/README.md#dungeonmaker-09) |

### 11.3.4 GraalLevelGen

The 2001 Windows Developer component declares package version `1.0.0-3`, separate from the installer's Executable `2.0.3-0` component; its level generator declares executable version `1.0.0.0`. Its two container representations have eight identical regular-file payloads: tools and documentation, with no main client, RC or NC executable in either inventory. This component version must not be used as a main-client version. [file][doc][bin] (tools/classic-tools/developer-component-2001.md#contents-and-purpose)

The help revised 6 May 2001 has thirteen colour rows, including dark red (196, 0, 0) for red trees alongside light-green forest (181, 239, 189). This is a documentation difference from the older twelve-colour contract below. Its image chooser advertises PNG, MNG and GIF, while the help specifies GIF and 8-bit PNG. MNG support is an interface declaration only. The exact editor's wider movie grammar and runtime network behavior remain unverified; absence of socket-library imports does not prove network absence. [doc][bin] (tools/classic-tools/developer-component-2001.md#generator-help-and-interface)

The selected generator image factory tests its extension-helper result after ASCII case folding against .gif, choosing between two object-construction paths while forwarding the original name. A positive helper result gates a virtual operation in the fallback constructor. This is a selected static dispatch boundary, not MNG recognition, a complete decoder, successful I/O or rendered output; the fallback helper/virtual implementations and runtime remain open. [bin] (tools/classic-tools/developer-component-2001.md#selected-image-factory-extension-choice)

The same component's selected animation-editor reader sets separate `LOOP`, `CONTINUOUS` and `SINGLEDIRECTION` flags; single direction also changes a local direction count from four to one. `SETBACKTO` copies the first remaining argument when one exists. The selected reset clears those flags and the target; the writer independently emits enabled flag lines in that order and emits `SETBACKTO` only for a nonempty target, then submits `ANIEND` before a virtual filename/output dispatch. The selected splitter trims edge bytes at or below ASCII space and splits on literal spaces without quote state; quoted spaces therefore do not form one argument on this path. Malformed input, full grammar, playback and successful disk output remain open; this is static exact-input behavior, not a later-editor or runtime contract [bin] (tools/classic-tools/developer-component-2001.md#selected-animation-flag-read-and-write-paths).

The selected SPRITE declaration reader requires six arguments before allocation: an integer identifier, an image string and four ordered integer fields. Missing arguments skip that branch; the five numeric fields share a converter with decimal/sign and hexadecimal-prefix paths, explicit status checks and error dispatch rather than a default-zero fallback. No additional local sign/positivity/rectangle check intervenes on the selected success path. Graphics units, full numeric domain and downstream exception recovery remain open [bin] (tools/classic-tools/developer-component-2001.md#selected-sprite-declaration-reader).

The selected exact-editor normal output-list construction has no dedicated GANI0001/GANI0002 signature submission, and the selected reader enters its line loop without a separate first-line version-discriminator comparison. Its selected result-assignment gate assigns the constructed animation to an initially empty local only when at least one frame exists; otherwise it frees the resource without that assignment. A later same-input tail read binds the normal continuation: after the shown cleanup calls, the epilogue reloads that local into the return register and returns its initial zero or the assigned animation. This is conditional on reaching normal cleanup continuation; cleanup completion and exception recovery remain unproved. Stored text carry, constructor/output effects and unproved I/O prevent turning these local observations into a universal signatureless-file or successful-load guarantee; the separately attributed movie editor remains distinct [bin] (tools/classic-tools/developer-component-2001.md#selected-signature-and-resource-result-boundary).

The selected writer's recorded class table binds its line-list output to file-stream construction and text/stream methods. Its text accessor sums item lengths plus two and appends CR then LF after each item, including an empty or final one, while the actual copy/allocation primitives and full encoding remain unbound. The file constructor requests CreateFileA with CREATE_ALWAYS; nonzero text length reaches WriteFile through a recorded stream method, and the counted wrapper checks returned versus requested count with an error-dispatch path on mismatch. Zero skips writing, not earlier stream construction. This binds static requests, not successful/durable output, cleanup, full runtime class state or byte-preserving native round trips [bin][doc] (tools/classic-tools/developer-component-2001.md#selected-line-list-output-dispatch).

The optional PLAYSOUND pair's checked wrapper uses a ten-byte parse result loaded through x87 and then stored by the caller in eight-byte fields. A nonzero status loads the result; zero takes shared error dispatch without an explicit wrapper default. The selected parser tests NUL after literal-space skipping and floating status, and saves/restores its control word while clearing exceptions; this is not complete prior floating-status restoration. Global decimal-marker state and arithmetic scaling remain unbound. The short-argument/selected exception branches assign both caller defaults 1.5/2.0. Full strict grammar, mandatory digits, locale, nonfinite/overflow/precision behavior, exception recovery, units and audio/playback remain open [bin] (tools/classic-tools/developer-component-2001.md#selected-floating-conversion-boundary).

The selected default-header readers explicitly clear HEAD/BODY when no value remains; otherwise they transform only the first value with a conditional slash/backslash delimiter-trim step and ASCII lowercase mapping. Universal basename/multibyte behavior remains unproved. PARAM/ATTR use a numeric suffix in the command token, require a value, admit stored indices 0–7/0–4 after subtracting one, and copy only the first value without that transformation. Missing values or converted out-of-range indices do not change slots in the selected branch; numeric errors dispatch separately. Full grammar and recovery remain open [bin] (tools/classic-tools/developer-component-2001.md#selected-default-header-readers).

The same exact editor serializes its sprite collection with minimum numeric-string lengths of four and image-string length fifteen, without truncating longer fields on that path. It emits nonempty DEFAULTPARAM slots 1–8 and DEFAULTATTR slots 1–5, but always emits DEFAULTHEAD and DEFAULTBODY lines. Stored frame/direction lists determine the ANI rows; placement reference priority is bound sprite, positive PARAM slot, then positive ATTR slot. Reference strings have minimum length four and the two following integer strings three. Frame text passes through a temporary line-list interface, not a byte-exact or playback guarantee. Full grammar, resolver limits, rendering and disk output remain open [bin] (tools/classic-tools/developer-component-2001.md#selected-sprite-default-and-frame-serialization).

The selected Generate World instruction path separately reaches forest and red-tree colour classification. Its classifier has thirteen colour entries, sums absolute differences across three channels, accepts totals strictly below 32, and rejects a negative pixel index. The selected initializer assigns names ending in `.graal`; the later serializer branches on `.nw`, otherwise writing `GR-V1.03` to its stream. This establishes the generated-name serializer branch subject to name preservation, not native output. Existing-level name preservation, native red-tree output, dynamic stream helpers and successful MNG decoding remain open. The older twelve-colour contract below is unchanged. [bin] (tools/classic-tools/developer-component-2001.md#selected-static-generation-path)

Caller-seeded analysis separately corroborates the generation routine's dimension scaling and staged call order, including the two colour-mask calls. The supplied boundary is an analyst assertion supported by independent instructions, not an automatically discovered original symbol. This function analysis excludes an exception-handler region and leaves one indirect call unresolved; it does not analyze the internal classifier/serializer bodies or establish native output. [bin] (tools/classic-tools/developer-component-2001.md#selected-static-generation-path)

The selected ANI reader groups accepted nonempty placement rows by four or one. Comma-separated placements require exactly three tokens: a first matching numeric sprite identifier or positive PARAM/ATTR suffix, then two converted integers. Placement selectors have no local eight/five upper bound; default-header slot limits are separate. ANIEND finalizes and appends a sufficiently populated pending frame; the earlier full-frame append has no direct finalizer call. This is not a runtime orientation or all-frame finalization guarantee [bin] (tools/classic-tools/developer-component-2001.md#selected-frame-reader-construction).

WAIT/PLAYSOUND prefix lines are carried only when a current frame exists. The selected finalizer resets a stored count to one and adds only the first integer argument from each eligible WAIT-prefix line. A sound record can carry the current count and an optional floating pair, with selected fallback constants 1.5 and 2.0. The shared filename-candidate helper is traced separately; floating conversion, numeric domain, units, timing and actual audio remain open. Stored data does not establish playback [bin] (tools/classic-tools/developer-component-2001.md#selected-frame-reader-construction).

The exact editor's shared file-input helper uses FindFirstFileA and a directory/date predicate: FileTimeToLocalFileTime is called without testing its return, then FileTimeToDosDateTime is tested. A positive direct branch attempts GetFullPathNameA with a 260-byte buffer. Otherwise paired caches can discard stale indexed entries before two root-search branches; the selected recursive search uses *.*, FindFirstFileA/FindNextFileA and FindClose. Cache/root state, traversal ordering and actual path/open/read results remain unproved [bin] (tools/classic-tools/developer-component-2001.md#shared-file-input-candidate-paths).

The GANI caller's nonempty global string is an alternate load-name candidate, not an established inline-content interface. Without it, the original request is tested for a dot. Only the dot-absent branch appends .gani to the trimmed/lowercased request and uses shared lookup; a dot-present request bypasses that helper. The paths join stream loading. PLAYSOUND calls shared lookup with its first argument and adds no extension; a nonempty candidate is stored, without proving audio execution. Global origin, multibyte names, loader encoding/recovery and runtime stay open [bin] (tools/classic-tools/developer-component-2001.md#shared-file-input-candidate-paths).

The selected existing-file initializer branch passes its generated output path through a stream helper and calls the reader with the same level object. The reader selects its text-level path from the eight-byte `GLEVNW01` content header, otherwise taking a classic path with `GR-V1.02`/`GR-V1.03` comparisons. The complete selected main/text reader normal bodies contain no direct original-object filename write; the selected text board helper only writes a tile. This explicit-flow boundary does not establish absence of alias effects in delegated helpers. The later write stage uses the current object's filename extension instead. Name preservation across intervening helpers, complete parsing/merge behavior, dynamic stream effects and native output remain open; no runtime test was performed [bin] (tools/classic-tools/developer-component-2001.md#selected-existing-level-reader-boundary).

The selected level-generator serializer ASCII-lowercases its extension-helper result before whole-result comparison with .nw; equality selects the text writer, while a different result takes the already described classic-signature output branch. This establishes the selected dispatch comparison, not arbitrary path/Unicode handling, name preservation or output success [bin] (tools/classic-tools/developer-component-2001.md#selected-writer-extension-comparison).

The exact level generator's conditional .nw writer assembles GLEVNW01 plus LF and 64 rows prefixed BOARD 0, an integer-formatted row counter via %d, and 64 0. For index `row*64 + column`, each unsigned sixteen-bit entry contributes two characters using `(entry >> 6) & 63`, then `entry & 63`. The retained image-initialized pointer chain binds alphabet A–Z, a–z, 0–9, + and /; 64 pairs and LF finish each row. Only the low twelve bits enter these pairs. Accumulated data/length reach virtual output dispatch, not proven disk success or sixteen-bit losslessness. Dynamic table state, full formatter/stream/error behavior, native roundtrip and name preservation stay open; default generated .graal names still select the separate classic branch, and this alphabet does not bind the Mac reader's mapping [bin] (tools/classic-tools/developer-component-2001.md#selected-text-board-construction).

The same exact generator's selected BOARD reader requires at least five items after removing the command: column, row and width use its integer helper, item four supplies encoded tiles, and item three (the layer position) is not read in this branch. Selected signed comparisons require coordinates zero through 63, positive width, column plus width at most 64, and at least twice-width characters; the sum/doubling use machine-width results, not a universal mathematical bounds guarantee. Each alphabet lookup result minus one supplies the high or low six-bit index; a negative result exits the row branch. Stores at `row*64 + column + pair_index` occur pair by pair, so a later rejected pair has no selected row-wide rollback; extra characters are not consumed. Full numeric grammar, overflow/recovery, dynamic table state, delegated helpers and native roundtrip remain open [bin] (tools/classic-tools/developer-component-2001.md#selected-text-board-reader).

The same exact generator's selected LINK parser requires a nonnull list and at least five remaining fields; its shorter path invokes error/exception helpers with Wrong link data!, without establishing whole-file recovery. Item zero passes through a name helper, items one through four through a floating helper, and optional destination strings five/six default to -1; exact -1 is replaced with playerx/playery respectively. The reader submits the link only after normal parser return. SIGN needs two remaining items to allocate a pending record and call its integer helper for coordinates; NPC needs three, assigning its image unless it is - and passing two coordinates through a floating helper. Both still set block-active state when allocation is skipped for insufficient fields. Active blocks precede command dispatch: SIGN adds original body lines plus LF only with a pending record; NPC accumulates original body lines plus LF separately. SIGNEND submits the pending sign, while NPCEND first transforms/assigns the accumulated body then submits its record; selected pending state is cleared. The selected normal loop exit instead calls pending-record cleanup without those collection submissions. Full name/numeric/end-marker grammar, body transformation, exception/EOF/I/O contracts, destructor effects and native roundtrip remain open [bin] (tools/classic-tools/developer-component-2001.md#selected-non-board-record-lifecycle).

The exact generator's selected classic packed-board consumer receives thirteen-bit tokens after GR-V1.02/GR-V1.03 comparisons, otherwise twelve on the selected path, without establishing acceptance of arbitrary headers. It requests bytes into a shifted bit reservoir, extracts low-width tokens and right-shifts the reservoir; the selected body does not test read success. A highest-selected-width-bit control sets the repeat count from the low eight bits, and a set bit of value 256 sets pair state; its absence does not clear earlier pair state. Data with count one takes priority, stores one sixteen-bit tile and advances the linear index without explicitly clearing pair or saved-first state. Otherwise the non-pair branch repeats the data token for a positive count then resets count to one; the pair branch saves a first token, then writes saved/current pairs for a positive count and clears saved/pair state and resets count. The outer index comparison with 4096 follows each whole iteration/group, not every store, and a group can cross the threshold. No row delimiter or file-EOF token is bound; the internal minus-one pending state is separate. Full stream exhaustion/errors, control-sequence grammar, native acceptance and roundtrip remain open [bin] (tools/classic-tools/developer-component-2001.md#selected-classic-packed-board-consumer).

The selected red-tree stage now has a complete static eighteen-call stamp mapping: a six-by-five base and neighbor-dependent edge/corner overlays on the staggered six-tile mask grid (`s = -1` for odd rows, otherwise zero). The mask's selected-colour sample and eight-by-ten scan gate active cells; the shared helper clips to world bounds, skips negative entries and stores sixteen-bit tile values at level-local cells. The numeric companion retains every selected condition, offset, dimension and row-major tile value. This is static mapping, not native output, rendered appearance or merge validation [bin] (tools/classic-tools/developer-component-2001.md#selected-red-tree-mask-and-stamp-mapping).

GraalLevelGen builds levels from a picture. The rules below give how the picture is read [doc] (tools/classic-tools/graal-level-gen.md#what-the-operator-does).

| Rule | Source |
| --- | --- |
| The input picture is 64 pixels per level across and down, saved as gif or 8-bit png | [doc] (tools/classic-tools/graal-level-gen.md#what-the-operator-does) |
| The pixel grid is `(width + 5) // 6` by `(height + 5) // 6` cells, each read at `(x × 6, y × 6)`; a colour matches when the sum of absolute channel differences is under 32 | [bin] (tools/generators-222/README.md#level-generator); [bin] (tools/level-tools-gaps/README.md#water-mountain-and-sand-edges) |
| Forest blits a 6×5 stamp of tiles 25–30, 41–46, 57–62, 73–78, 89–94 at `(x × 6, y × 6 + 1)`, shifted 3 tiles left on odd rows | [bin] (tools/generators-222/README.md#level-generator) |
| Other colours write one fill tile: water 12, mountains 80, flowers 4, sand 5, puddle 6, puddle stone 7, small stones 8, big stone 9, swamp 10, bushes 11; grass and unknown colours write nothing | [bin] (tools/generators-222/README.md#level-generator) |
| Water, mountain and sand edges are blitted from neighbour flags; the stamp-to-shore table is unmeasured | [bin] (tools/level-tools-gaps/README.md#water-mountain-and-sand-edges) |
| nw-gmap names are `world_a-01.nw` to `world_z-99.nw`, and the gmap is `WIDTH`, `HEIGHT` and quoted `LEVELNAMES` rows; edge links use the 0/61 arrivals | [doc][bin] (tools/generators-222/README.md#level-generator) |
| graal-txt names are prefix + column + `-` + row + `.graal`; nw-txt names drop the dash and end in `.nw`; column letters are `a` + index mod 26 with a leading letter from 26 levels across; the row is 1-based with leading zeros from 10 and 100 levels down | [bin] (tools/level-tools-gaps/README.md#graal-txt-and-nw-txt) |
| `bigmap.txt` is one row per line of `"name","name"` (the editor's M-key map) | [bin][doc] (tools/level-tools-gaps/README.md#graal-txt-and-nw-txt) |
| A second run on existing levels keeps their links and NPCs and paints only the new non-grass tiles | [doc] (tools/generators-222/README.md#level-generator) |

Colour table, the same in the December 2000 build and the nw-gmap build [doc][bin] (tools/classic-tools/graal-level-gen.md#what-the-operator-does); [doc][bin] (tools/generators-222/README.md#level-generator):

| Index | Meaning | RGB | Source |
| ---: | --- | --- | --- |
| 0 | grass, not drawn | 24, 140, 24 | [doc] (tools/generators-222/README.md#level-generator) |
| 1 | forest | 181, 239, 189 | [doc] (tools/generators-222/README.md#level-generator) |
| 2 | water | 0, 0, 255 | [doc] (tools/generators-222/README.md#level-generator) |
| 3 | mountains | 128, 0, 0 | [doc] (tools/generators-222/README.md#level-generator) |
| 4 | flowers | 255, 0, 0 | [doc] (tools/generators-222/README.md#level-generator) |
| 5 | sand | 150, 110, 0 | [doc] (tools/generators-222/README.md#level-generator) |
| 6 | puddle | 0, 255, 255 | [doc] (tools/generators-222/README.md#level-generator) |
| 7 | puddle stone | 0, 179, 179 | [doc] (tools/generators-222/README.md#level-generator) |
| 8 | small sand stones | 113, 82, 0 | [doc] (tools/generators-222/README.md#level-generator) |
| 9 | big sand stone | 83, 61, 0 | [doc] (tools/generators-222/README.md#level-generator) |
| 10 | swamp | 0, 106, 0 | [doc] (tools/generators-222/README.md#level-generator) |
| 11 | bushes | 0, 66, 0 | [doc] (tools/generators-222/README.md#level-generator) |

## 11.4 gif2mng

gif2mng converts images for the client. The rules below say what it does [bin] (tools/gif2mng.md#gif2mng).

| Rule | Source |
| --- | --- |
| A GIF converter with banner date 2004-06-03, units `UGif` and `UMNG`, zlib linked | [bin] (tools/gif2mng.md#gif2mng) |
| One frame becomes PNG, two or more become MNG | [bin] (tools/gif2mng.md#gif2mng) |
| `-b` rewrites the existing palette to the seven Graal body-colour slots and forces transparent index 2; it does not add a second palette (the slots' draw roles are → §2.6.3) | [bin] (tools/gif2mng.md#gif2mng) |
| The seven slot RGB values and the MNG `TERM` delay fields are unmeasured | [doc] (tools/level-tools-gaps/README.md#gif2mng) |

## 11.5 RemoteControl and NPC Control

The RC and NC wire protocols, logins and commands are → §7; the RC lineage from `GSERV014` to `GSERV023` is → §7.1. This section lists the recovered staff-client binaries and what each shows.

| Binary | Toolkit | Behaviour | Source |
| --- | --- | --- | --- |
| `RemoteControl.exe` (classic `rc.rar` line) | Delphi | server-list connect screen; registry prefs, a local startup script and password fields; NPC attributes, script and flags, NPC level list, local NPCs; player count and NPC-server status; account and player editors; deflate | [bin] (recovered-drive-tools/ghidra-analysis/RemoteControl_classic/SUMMARY.md) |
| custom `remotecontrol.exe` and a UPX `Agret_RC.exe` variant | Delphi | the classic RC role with a blue theme and a text config with nickname and UI-colour keys; the unpacked `Agret_RC.exe` is a different build | [bin] (recovered-drive-tools/ghidra-analysis/remotecontrol_custom/SUMMARY.md) |
| `RemoteControl-NW.exe` (New World packs, NC V2 pack) | Delphi | account and player editors and a database account search by admin level, admin worlds and block state; admin message and broadcast, edit account, update level, disconnect, ban, away-on-close, HTML in PMs | [bin] (recovered-drive-tools/ghidra-analysis/RemoteControl-NW/SUMMARY.md) |
| `RemoteControl3.exe` (RC3 beta, also in a 5.x pack) | GTK on Windows | server list, version and password fields; list-server and separate NPC-server connections; player list with mass PM and admin message, NPC lists, level-NPC dump, folder and config pages, profile, rights, account and access editors; ban with time and reason, warps, disconnect, update level, separate NC chat; bzip2 and zlib; highlighters for Graal script, ini, Pascal and C++ | [bin] (recovered-drive-tools/ghidra-analysis/RemoteControl3/SUMMARY.md) |
| `NPCControl.exe` (`nc7132001`, July 2001) | Delphi | a text config of server name, port and password mirrored in the registry; NPC and weapon management, take a script from a class, edit weapon scripts, local NPCs; deflate | [bin] (recovered-drive-tools/ghidra-analysis/NPCControl/SUMMARY.md) |

## 11.6 Level editor

The built-in editor, with 2.22 as the reference and every other build as a delta. The 2.05-specific in-client behaviour is → §4.9. Formats it reads and writes are → §3.1 [2.22] (tools/level-editor/README.md#classic-graal-level-editor-notes-by-version).

### 11.6.1 Entering, window and modes (2.22)

In 2.22 the editor is a mode of the game window. The rules below give how it is entered and laid out [2.22] (tools/level-editor/222-reference.md#1-entering-and-leaving).

| Rule | Source |
| --- | --- |
| The editor is the `TAdventure` main form in a second mode; the same exe plays and edits | [2.22] (tools/level-editor/222-reference.md#1-entering-and-leaving) |
| F4 opens it and is refused online ("You cannot open the editor in the online mode."); from a tutorial level it opens a new empty level | [2.22] (tools/level-editor/222-reference.md#1-entering-and-leaving) |
| F5 opens Load level; P or Play returns to the game on the current level, saving every modified level first since 2.13 | [2.22] (tools/level-editor/222-reference.md#1-entering-and-leaving) |
| A level path as the first command-line argument skips the login screen and opens it in the editor | [2.22] (tools/level-editor/222-reference.md#1-entering-and-leaving) |
| F10 toggles the window border; Esc warns before leaving; dropping a text file creates an NPC from it | [2.22] (tools/level-editor/222-reference.md#1-entering-and-leaving) |
| Board view: 64 × 64 tiles at 16 px with scroll bars, wheel and arrow-key scrolling | [2.22] (tools/level-editor/222-reference.md#2-window-and-tool-modes) |
| Toolbar order: New, Open, Save, Save as, Undo board copy, Cut, Copy, Paste, Delete, Turn selection into a warp field, Edit links, Edit signs, selection-as-text (2.16), Close, Play | [2.22] (tools/level-editor/222-reference.md#2-window-and-tool-modes) |
| One tab per open level; Close asks about unsaved changes | [2.22] (tools/level-editor/222-reference.md#2-window-and-tool-modes) |
| Palette modes: predefined object (stamp), tile palette, baddies/NPCs/chests, predefined NPCs (`defnpc*.txt` with an `#EDIT` grid) | [2.22] (tools/level-editor/222-reference.md#2-window-and-tool-modes) |
| Blocking, foreground and terrain overlays are computed from the type table, not stored | [2.22] (tools/level-editor/222-reference.md#2-window-and-tool-modes) |
| Editor control-NPCs (2.13): `editnpc<Name>.txt` scripts editor actions with `mousex`, `mousey`, `mousescreenx`, `mousescreeny` and `mousebuttons` (left 1, middle 2, right 4); only tile changes are supported | [2.22] (tools/level-editor/222-reference.md#2-window-and-tool-modes) |
| M builds a PNG map image of the level, and of a gmap from 2.16 rev 7 | [2.22] (tools/level-editor/222-reference.md#2-window-and-tool-modes) |
| The mouse state machine (select, drag, drop, double-click by kind) is known only in outline: left drag selects or paints, right button on an object clones it, right button elsewhere flood-fills, double-click opens an object's dialog or makes a tile the background tile | [2.22] (tools/level-editor/222-reference.md#2-window-and-tool-modes) |

### 11.6.2 Level model (2.22)

The editor holds a level as a set of lists. Each row gives one list and what an element holds [2.22] (tools/level-editor/222-reference.md#3-level-model).

| List | Element | Source |
| --- | --- | --- |
| board | 64 × 64 16-bit tile ids, index y × 64 + x | [2.22] (tools/level-editor/222-reference.md#3-level-model) |
| links | destination, x, y, w, h, new-x text, new-y text | [2.22] (tools/level-editor/222-reference.md#3-level-model) |
| signs | x, y in tiles, text | [2.22] (tools/level-editor/222-reference.md#3-level-model) |
| chests | x, y, item, sign index | [2.22] (tools/level-editor/222-reference.md#3-level-model) |
| NPCs | image or none, x, y in fractional tiles, script | [2.22] (tools/level-editor/222-reference.md#3-level-model) |
| baddies | x, y, type, three verse strings | [2.22] (tools/level-editor/222-reference.md#3-level-model) |
| heights | optional 9 × 9 floats | [2.22] (tools/level-editor/222-reference.md#3-level-model) |
| cache | recently loaded levels, for the link walker and gmaps (2.17 on) | [2.22] (tools/level-editor/222-reference.md#3-level-model) |

### 11.6.3 Open and save (2.22)

The rules below give how the 2.22 editor opens and saves levels [2.22] (tools/level-editor/222-reference.md#open).

| Rule | Source |
| --- | --- |
| The open filter is `Graal levels (*.graal, *.nw)`; several files open in their own tabs | [2.22] (tools/level-editor/222-reference.md#open) |
| The loader branches on the first eight bytes: `GLEVNW01` text; `GR-V1.00`–`1.03` binary (13-bit codes for 1.02/1.03, 12-bit for 1.00/1.01); `Z3-V1.03`/`1.04`; anything else is rejected ("Unsupported file type!", no caller found) | [2.22] (tools/level-editor/222-reference.md#open) |
| The public 2.1.0.0 image raises that dialog: caption `Warning`, text `Unsupported file type!`, and it does not load. A matching header sets `Level loaded`. The 2.22 dialog caller remains open. In the separately examined v22 (2.1.0.4) input, selected gated drawing submits `failed` from its rejection flag, while the warning literal is separately localized through a key ending in `-Error6` | [bin] (client-internals/graal2002-level-open.md#open-gate) |
| `GR-V1.04` is read only by the weblevels cache path, not by the editor | [2.22] (tools/level-editor/222-reference.md#open) |
| The text reader rules (layer field ignored, row skipping, 12-bit tile ids, `LINK` defaults, `BADDY` clamp, `HEIGHTS` only when an overlay exists) are → §3.1.3 | [2.22] (tools/level-editor/222-reference.md#the-glevnw01-text-reader-222) |
| Save (Ctrl+S) is save-all: it commits a floating paste, then saves every modified level with a file name plus the current one, deleting the old file and writing in place; a modified map is saved too; the status bar shows "N Level(s) saved" | [2.22] (tools/level-editor/222-reference.md#save-222) |
| The extension picks the format: `.nw` writes GLEVNW01, anything else GR-V1.03; the editor never writes Z3-V1, GR-V1.00–1.02 or GR-V1.04 | [2.22] (tools/level-editor/222-reference.md#save-222) |
| The text writer emits `HEIGHTS` only when the overlay is marked modified (2.05 never does) | [2.22] (tools/level-editor/222-reference.md#save-222) |
| Chests and baddies are written only when two obfuscated session-mode flags are both clear; otherwise only the terminators; the same flags gate the loaders; that they are a New World mode switch is an inference | [2.22][inf] (tools/level-editor/222-reference.md#save-222) |
| 2.22 deletes before writing, so a crash loses the level; the 2.3 change log says the editor then writes a copy and renames it | [2.22] (tools/level-editor/222-reference.md#safety) |

### 11.6.4 Editing tools (2.22)

The rules below give the editor's tools and how tiles and tile definitions are addressed [2.22] (tools/level-editor/222-reference.md#5-tiles-and-the-sheet).

| Rule | Source |
| --- | --- |
| Tile ids are 0–4095 on the 2048 × 512 sheet; the id → sheet mapping is → §3.5.1 | [2.22] (tools/level-editor/222-reference.md#5-tiles-and-the-sheet) |
| A tile definition line is `image,prefix,type,x,y`; type 0 is the old order and type 1 the new; type 4 pastes its image (8-bit palette PNG) into the tile sheet at pixel (x, y) and does not change walking, which follows the board's tile codes (lab, 2026-11-19; → §3.5.2) | [2.22][file][bin][lab] (formats/tiledef-type4-2026-11-16.md); [2.22] (tools/level-editor/222-reference.md#5-tiles-and-the-sheet) |
| Palette: click picks one tile, drag picks a block that pastes as a floating selection; double-click sets the background tile, which fills new levels | [2.22] (tools/level-editor/222-reference.md#5-tiles-and-the-sheet) |
| Undo covers board tiles only: a rectangle snapshot before each write, at most 128 records per tab | [2.22] (tools/level-editor/222-reference.md#6-selection-paste-undo-fill) |
| Draw mode: with one tile selected, left drag paints (1.41); flood fill with the right button (2.00), Shift for complete objects only, and the background tile when nothing is selected | [2.22] (tools/level-editor/222-reference.md#6-selection-paste-undo-fill) |
| Turn selection into a warp field: a link over the selection with new x `playerx` and new y `playery`, then the first matching edge rule: starts in column 63 → new x 0; row 63 → new y 0; column 0 and one wide → new x 61; row 0 and one high → new y 61 | [2.22] (tools/level-editor/222-reference.md#6-selection-paste-undo-fill) |
| Stamps come from `objects<set>.txt` in GOBJSET01 (→ §3.4); add-selection inserts after the chosen stamp and Save objects rewrites the set; placing writes tile ids only; sets arrived in 2.04 | [2.22] (tools/level-editor/222-reference.md#7-stamps-predefined-objects) |
| Edit links (L): Linkfile, X, Y, W, H, New X, New Y; Load opens the destination in a tab; the dialog refuses invalid fields with "Wrong values! Type in a filename…"; arrival text is stored as typed | [2.22] (tools/level-editor/222-reference.md#8-links) |
| The engine evaluates an arrival such as `playery+10` at warp time: 2.22 lands at the evaluated position (→ §11.6.4) | [lab] (protocol/lab-appe-hosta-2026-11-20.md#link-arrival-offsets-on-222-e601) |
| Edit signs (S): X, Y, New, Delete; a (0, 0) sign is not drawn and is used by index from chests and `say n`; text is in the sign alphabet (→ §3.6); trailing empty lines are removed | [2.22] (tools/level-editor/222-reference.md#9-signs) |
| Chest dialog: item, sign index, Sign button; items in index order `greenrupee, bluerupee, redrupee, bombs, darts, heart, glove1, bow, bomb, shield, sword, fullheart, superbomb, battleaxe, goldensword, mirrorshield, glove2, lizardshield, lizardsword, goldrupee, fireball, fireblast, nukeshot, joltbomb, spinattack`; a new chest is item 1, sign −1 | [2.22] (tools/level-editor/222-reference.md#10-chests) |
| Baddy dialog: ten types (Gray, Blue, Red, Shooting and Swamp Soldier, Frog, Spider, Golden Warrior, Lizardon, Dragon) and three verses; types 4–6 disable and save empty verses; a new baddy says "Stop!" and "Ouch!" | [2.22] (tools/level-editor/222-reference.md#11-baddies) |
| NPC dialog: image, script, Test, Style, Find; `//#EDIT name value` and `//#COMMENTS text` markers; predefined NPCs replace each named variable on drop; NPC positions survive a binary save only as whole and half tiles | [2.22][inf] (tools/level-editor/222-reference.md#12-npcs) |
| Multi-level editing (2.12): when an NPC calls `setmap` the neighbours show together; scroll by dragging the player or with arrows; a big cursor on maps (2.13) | [2.22] (tools/level-editor/222-reference.md#14-tabs-maps-and-multi-level-editing) |
| Other dialogs: load by name, log window, `TShowImg` (role unmeasured), variable editor, tile-array window | [2.22] (tools/level-editor/222-reference.md#15-other-dialogs) |

**Settled question, formerly E#601: Whether link arrival offsets are evaluated.** Whether the client evaluates an offset in a link's arrival field, such as `playery+10`, was open between the editors' verbatim storage and the level authors' usage; a lab link settled it [lab] (protocol/lab-appe-hosta-2026-11-20.md#link-arrival-offsets-on-222-e601).

| Part | Discussion | Source |
| --- | --- | --- |
| Claims | A: arrival fields may hold `playerx` or `playery` plus an offset, and 21 archived arrivals do. B: the editors store the text verbatim | [2.22] (tools/level-editor/222-reference.md#8-links); [2.22] (tools/level-editor/formats-crossref.md#batch-f-decomp-findings-2026-10-25-f-pr-39) |
| Settled | On 2.22 a link with arrival `playerx playery+10`, entered at y about 20, sent the player to (30, 30); a plain `30 40` control arrived at (30, 40). The client evaluates the expression; the editors only store it | [lab] (protocol/lab-appe-hosta-2026-11-20.md#link-arrival-offsets-on-222-e601) |
| Verdict | Verified on 2.22; both claims hold, at different stages | [lab] (protocol/lab-appe-hosta-2026-11-20.md#link-arrival-offsets-on-222-e601) |

Keys, 2.22 [2.22] (tools/level-editor/222-reference.md#13-keys):

| Key | Action | Source |
| --- | --- | --- |
| Ctrl+N, Ctrl+O, Ctrl+S | New, Open, Save (save-all) | [2.22] (tools/level-editor/222-reference.md#13-keys) |
| Ctrl+Z, Alt+Backspace | Undo board copy | [2.22] (tools/level-editor/222-reference.md#13-keys) |
| Ctrl+X / Shift+Del, Ctrl+C / Ctrl+Ins, Ctrl+V / Shift+Ins, Del | Cut, Copy, Paste, Delete | [2.22] (tools/level-editor/222-reference.md#13-keys) |
| L, S, P, M | Edit links, Edit signs, Play, map image; ignored while a side-panel combo has focus | [2.22] (tools/level-editor/222-reference.md#13-keys) |
| Ctrl+Q | batch re-save of every level named in the loaded map, by extension (2.17.1, 2.22) | [2.22] (tools/level-editor/222-reference.md#13-keys) |
| F10, Esc | border toggle, warning before leaving | [2.22] (tools/level-editor/222-reference.md#13-keys) |

### 11.6.5 Builds as deltas from 2.22

Other builds' editors are described as differences from 2.22. Each row gives a build and its delta [2.17] (tools/level-editor/version-deltas.md#5-deltas-as-a-checklist-per-build-relative-to-222).

| Builds | Delta | Source |
| --- | --- | --- |
| 2.17.1 | none found; same class list | [2.17] (tools/level-editor/version-deltas.md#5-deltas-as-a-checklist-per-build-relative-to-222) |
| 2.05, rev 1, rev 2 | no heights, cache, tiles-array or log windows, no predefined NPCs; separate person-image and script dialogs; a sign-codes window; open filter `*.graal`; the map parser present from rev 1 but dormant; GLEVNW01 first appears; the chest clamp is gone | [2.05] (tools/level-editor/version-deltas.md#3-formats-per-build) |
| 2.0 rev 3 to 2.04 | no GLEVNW01 reader or writer; `.zelda` dropped from the open filter at 2.0 rev 3 (the reader still accepts it); object sets and tile definitions from 2.04; chests clamped to 0–62 and NPCs to 0–63 on load | [2.04][inf] (tools/level-editor/version-deltas.md#3-formats-per-build) |
| 2nd Graal to 2.0 rev 2 | read GR-V1.00–1.03 and Z3-V1.03/1.04, save GR-V1.03; filter `*.graal, *.zelda`; same clamps | [1.39][2.00] (tools/level-editor/version-deltas.md#3-formats-per-build) |
| 1.28b2 to 1.33 | baddy class still named opponent; character NPC dialog present | [bin] (tools/level-editor/version-deltas.md#2-class-timeline-of-the-built-in-editor) |
| before 1.28b2 | no character dialog or level class; 2nd Graal adds chest and person dialogs, 3rd Graal the flags dialog; 1st Graal reads only Z3-V1 and has no chest or NPC dialog | [bin] (tools/level-editor/version-deltas.md#2-class-timeline-of-the-built-in-editor) |
| New World betas | no chest and no baddy editor or class; heights and map in beta 1; text format in the beta's own `levelformat.txt` | [bin] (tools/level-editor/version-deltas.md#2-class-timeline-of-the-built-in-editor) |
| 2.1 test builds | combined NPC dialog, predefined NPCs, no sign-codes window | [bin][doc] (tools/level-editor/version-deltas.md#2-class-timeline-of-the-built-in-editor) |
| 2.31 | no editor dialogs; the level model and GR-V1.04 reader remain for the game; no GLEVNW01 | [2.31] (tools/level-editor/version-deltas.md#3-formats-per-build) |

The rules below give the loader limits that differ between builds [bin] (tools/level-editor/version-deltas.md#3-formats-per-build).

| Rule | Source |
| --- | --- |
| The load clamps are compares against 62 for chests and 63 for NPCs in the 1.39, 2.00 and 2.04 loaders, absent from 2.05 on; a chest at x = 63 loads at 62 up to 2.04 | [bin] (tools/level-editor/version-deltas.md#3-formats-per-build) |
| The baddy section ends at a record shorter than three bytes or whose first byte is 0x80 or more, with no x = 0 test, in 1.39, 2.00, 2.05, 2.17.1 and 2.22 | [bin] (tools/level-editor/formats-crossref.md#batch-f-decomp-findings-2026-10-25-f-pr-39) |
| The editor writes double runs (`ABAB…`, up to 64 pairs) in GR-V1 boards, and a newline after each chest record | [2.22] (tools/level-editor/formats-crossref.md#formatslevel-binarymd-and-level-binary-clientmd) |

Change-log dated editor features, from the shipped `newfeatures` files [doc] (tools/level-editor/version-deltas.md#4-change-log-dated-features):

| Version | Features | Source |
| --- | --- | --- |
| 1.41 | drag painting with one tile, M map PNG, status-bar position and tile, double-click background tile, no selection outside the level, drop a text file to make an NPC, trailing sign lines trimmed, new levels use the background tile | [doc] (tools/level-editor/version-deltas.md#4-change-log-dated-features) |
| 2.00 | flood fill with the right button | [doc] (tools/level-editor/version-deltas.md#4-change-log-dated-features) |
| 2.04 | object sets; `addtiledef`, `addtiledef2`, `removetiledefs` | [doc] (tools/level-editor/version-deltas.md#4-change-log-dated-features) |
| 2.1 | predefined NPCs, merged sign-code and add-NPC windows, multi-tile palette selection, F4 on a tutorial opens an empty level | [doc] (tools/level-editor/version-deltas.md#4-change-log-dated-features) |
| 2.12 | multi-level editing on `setmap`, scrolling by player drag or arrows | [doc] (tools/level-editor/version-deltas.md#4-change-log-dated-features) |
| 2.13 | scrollbars on single levels, big cursor on maps, Play saves all, editor control-NPCs | [doc] (tools/level-editor/version-deltas.md#4-change-log-dated-features) |
| 2.13 rev 3 | dropped objects can be released and moved; caching and Play position fixes | [doc] (tools/level-editor/version-deltas.md#4-change-log-dated-features) |
| 2.15 | wheel scrolling, arrow scrolling on single levels | [doc] (tools/level-editor/version-deltas.md#4-change-log-dated-features) |
| 2.16 | selection-as-text button, `showimg` and `putnpc` in editor NPCs, map-level fixes; M on gmaps from rev 7 | [doc] (tools/level-editor/version-deltas.md#4-change-log-dated-features) |
| 2.3 | editor and client become separate exes; write-copy-and-rename saving; filename cache | [doc] (tools/level-editor/version-deltas.md#4-change-log-dated-features) |

## 11.7 Other tools

Other period tools are listed here. Each row gives a tool, what it does and the files it uses [bin][doc] (tools/classic-tools/text-convert.md#textconvert).

| Tool | What it does | Files | Source |
| --- | --- | --- | --- |
| TextConvert | on start, walks the current folder and subfolders and converts every GR-V1 level to GLEVNW01, links included; no socket | GR-V1.00–1.03 in, GLEVNW01 out; errors `Wrong link data!`, `Wrong chest data!`, `Decompression error!` | [bin][doc] (tools/classic-tools/text-convert.md#textconvert) |
| Graal Character Designer 1.2.7 (Nov 1999) and GChar 1.0 | offline character-look editors; need `headsconfig.txt`, `levels\heads\`, `levels\gifs\`, `levels\webgifs\`; import `*.chi` files and rename them `*.chr`; no socket | `CHR:1.00<name>=<head gif>,<male\|female>,<five colour names>`, one line; GChar keeps `GChar.ini` (`drawmethod`, `headmode`, `graaldir`) | [bin][doc][file] (tools/classic-tools/character-designer.md#graal-character-designer-and-gchar) |
| `gserverstat`, `gserverstat2`, `statmaker` (1999 gserver tree) | HTML leaderboards on standard output, 14 modes (kills default), top 50, load-only accounts and the account named `super` skipped; `statmaker` loops with 10 s and 600 s sleeps; no socket | reads `weapons.txt`, `accountslist.txt`, `accounts/accN.txt` (→ §5.1) | [bin][src][file] (tools/classic-tools/gserverstat.md#gserverstat-and-gserverstat2) |
| Classic listserver `serverlist3` | list server ELF with MySQL; protocol → §6 | config keys `clientsport`, `serversport`, `playerlimit`, `databaseserver`, `showmore`; status files beside the process | [bin] (tools/classic-tools/serverlist3.md#start-and-config) |
| Win32 `ListServer.exe` | Delphi directory helper reading an ini server list (→ §7) | ini, registry | [bin] (recovered-drive-tools/ghidra-analysis/ListServer/SUMMARY.md) |
| Script Editor 2.53 | GS1 NPC and weapon script editor with templates and a find-NPC helper | GS1 scripts | [bin] (recovered-drive-tools/ghidra-analysis/scripteditor/SUMMARY.md) |
| BytecodeViewer | console dump of a GS2 bytecode capture: skips the first byte, then the information section, function names, strings and bytecode, with opcode names from `BytecodeViewer_defs.txt` (GS2 bytecode → §8) | GS2 bytecode | [src] (recovered-drive-tools/ghidra-analysis/BytecodeViewer/SUMMARY.md) |
| Assimilator ("GIF2PNG") | offline batch checker and converter for scripts, levels, text and animations | asset files | [bin] (recovered-drive-tools/ghidra-analysis/Assimilator/SUMMARY.md) |
| PNGView | offline image viewer | PNG | [bin] (recovered-drive-tools/ghidra-analysis/PNGView/SUMMARY.md) |
| TilesEditor (39ster, Reborn line) | offline 64-bit Qt editor for levels, tiles, links, chests and NPCs (anonymous and external classes), layers, grid snap, map export | levels | [bin] (recovered-drive-tools/ghidra-analysis/TilesEditor/SUMMARY.md) |
| Recovered third-party trainers (AutoIt and VB6 macro tools such as AutoD, WaterGet and the AFK bots) | AFK chat bots, input macros and chat or costume spam that act on the stock client's window from outside; read statically, none run; groups and tool-by-tool behaviour → §4.10.1.4 | — | [bin] (recovered-hacks/TRAINER_RE_NOTES.md); [bin] (recovered-hacks/behaviour-models.md); [bin] (recovered-hacks/static-2026-11-01/README.md); [doc] (recovered-hacks/THREAT_TAXONOMY.md) |
| DClient setup | a VB6-era installer bootstrap; its cabinet is truncated, so the client cannot be rebuilt | — | [bin] (recovered-drive-tools/ghidra-analysis/DClient_setup/SUMMARY.md) |

### 11.7.1 LevelFiller (2001)

LevelFiller, the NewWorld team's theme filler, scatters tile objects (flowers, bushes, trees, rocks) over `GLEVNW01` levels so a plain level looks hand-made, and can append NPCs to many levels at once. It shipped with a level viewer and with LFThemeMaker, a generator of random-patch themes. Version 0.6 (2001-06-29) is intact and was read; 0.7 (2001-07-04) survives only as its documentation and form text, because the first 604,160 bytes of both copies are zero [bin][doc] (tools/levelfiller.md#what-we-hold).

The theme file (`.nwt`) is INI-like text. The rules below give its parts [doc][bin] (tools/levelfiller.md#theme-nwt).

| Part | Rule | Source |
| --- | --- | --- |
| `[theme]` | `name=` and `author=` | [doc][bin] (tools/levelfiller.md#theme-nwt) |
| `[rules]` | `repbase=<tile>` (optional, the background tile to fill over), `base=<tile>` (the background of a preview level), then `<object>=<quantity>[\|<replace tile>]`; a rule with no replace tile uses `base`; `;` starts a comment | [doc][bin] (tools/levelfiller.md#theme-nwt) |
| `[objects]` | `<name>` on its own line opens an object; dotted properties (`.author=`, the border lines `.top=`, `.left=`, `.bttm=`, `.rght=` as `percent,object`); then tile rows of two `BOARD` characters per cell, a pair of spaces being transparent | [doc][bin] (tools/levelfiller.md#theme-nwt) |
| complex objects | a name followed by `*` holds script text, not tile rows; `<` and `>` inside it are saved as `#l` and `#g` | [doc][bin] (tools/levelfiller.md#theme-nwt) |
| order and limits | rules are tried in file order, so earlier objects take the space first; names are case sensitive and may not contain `(`, `)`, `<`, `>`; at most 200 objects in 0.6 and 1,024 in 0.7 | [doc][bin] (tools/levelfiller.md#theme-nwt) |
| presets | `Levelfill.dat` is an `[objects]` body of 90 preset objects | [file] (tools/levelfiller.md#theme-nwt) |
| quantity | `n` placements; `p%` of the level's cells, `Round(width × height × p / 100)`, each attempt subtracting the object's own area; `r(a,b)` a random integer (also as `r(a,b)%`); `c(p%,n)` the number of hits in n rolls of p %; a placement with no room is dropped | [bin][doc] (tools/levelfiller.md#quantity) |
| level I/O | reads the 64 `BOARD` rows into a 64 × 64 grid and keeps every other line as an opaque tail; writes `GLEVNW01`, 64 lines `BOARD 0 <y> 64 0 <128 characters>`, then the tail unchanged (→ §3.1.3) | [bin] (tools/levelfiller.md#level-io) |
| settings | `LEVELFILL.ini` `[config]`: `edgessetting`, `autosave`, `autodebug`, `picsfile` (the `pics*nw.png` tileset it draws with), `deftheme`; `levelfill.<app>.ini` in plug-in mode | [bin] (tools/levelfiller.md#ini) |

Placement goes rule by rule. The steps below are those of 0.6, which the 0.7 notes say did not change [bin] (tools/levelfiller.md#placement).

| Step | Rule | Source |
| --- | --- | --- |
| 1 | evaluate the quantity to a remaining amount | [bin] (tools/levelfiller.md#placement) |
| 2 | while it is above 0, pick `row = Random(H')` then `col = Random(W')`, the level size less the object's size when "keep inside the level" is ticked, with Delphi's `Random` (`RandSeed × 0x08088405 + 1`) | [bin] (tools/levelfiller.md#placement) |
| 3 | a position fits when every cell of the object's bounding box, transparent cells included, holds the replace tile; outside the level the neighbouring level is read when "fill across levels" is on and it is loaded, otherwise the fit fails | [bin] (tools/levelfiller.md#placement) |
| 4 | up to three positions per placement; on a fit the non-blank cells are written, into the neighbour for an overhang; a complex object is evaluated first and placed as what it builds or returns | [bin] (tools/levelfiller.md#placement) |
| 5 | subtract 1, or the area for `%`, whether or not a fit was found | [bin] (tools/levelfiller.md#placement) |
| neighbours | "fill across levels" keeps five neighbour grids (four sides and one corner); which corner was not pinned down | [bin] (tools/levelfiller.md#placement) |
| borders | after all placements of a rule, touching copies get border objects on their outer edges only, each with its given chance; from the readme, the border code itself was not traced | [doc] (tools/levelfiller.md#borders) |

The object language of complex objects ends statements with `;` and takes `//` and `/* */` comments. Its forms are `setsize(w,h)` (required before `add`), `setworkarea(x,y,w,h)` and `unsetworkarea`, `add(obj,n)` and `add(obj,x,y)` (a tile written `*AA`), `return(obj)`, `r(a,b)`, `c(p%,n)`, `round(x)`, `if`, and from 0.7 `while` and `for (v=a,b[,step])`; variables with `+ - * / ^` (integer division), `=` or `==`, `not`, `and`, `or`; and `debug(v)`, `debug(*)` and `msg('text'&10'more')` [doc][bin] (tools/levelfiller.md#object-language-complex-objects).

The command line runs it as a plug-in of another editor, as Greaditor did on a temporary copy of the open level: `/n:<app>` (plug-in mode, autosave, the host in the title), `/l:"a.nw[,b.nw…]"` the levels, `/o:"caption"`, `/t:"theme.nwt"`, `/silent` (apply, save and exit; needs `/t` and `/l`) and `/log:"file"` [bin] (tools/levelfiller.md#command-line-plug-in-mode).

LFThemeMaker turns a `.tm` recipe (`[Tiles]` sixteen tiles, one per corner mask; `[Objects]` size and density ranges and a base name; `[Theme]` the object count, the quantity per object such as `c(5%,1)`, and the output) into a `.nwt` of random blobs. Each cell takes `Tile[mask]`, the mask being its four corners: top-left 1, top-right 2, bottom-right 4, bottom-left 8, with mask 0 written blank; checked on the shipped `default.nwt` against `LightGrass_on_Grass.tm` [bin][file] (tools/levelfiller.md#lfthememaker-tm--nwt).

### 11.7.2 Small utilities

The small player and staff utilities of the period were read statically; packed ones were unpacked in an offline lab VM first. Each row gives one tool and what it does [bin] (tools/small-utilities-2026-11-14.md).

| Tool | What it does | Source |
| --- | --- | --- |
| Graal Messenger (2012) | a fan-made buddy list, PM and server browser for the 6.x login (MinGW C++, GTK, boost asio): it logs in to the listserver on 14922 with type 7, a key byte and `G3D30123rc2`, then account and password; and to the `Login` server on 14900 with type 5, a key byte, `G3D14097`, account, password and an identity line `win,<a>,<b>,<c>,"Hi There!"` cut from a fixed filler. On connect it sends `GraalEngine,lister,options,globalpms=true,buddytracking=true,showbuddies=true`, `GraalEngine,lister,verifybuddies,1,-1` and `GraalEngine,pmservers,""`, and from its windows `GraalEngine,lister,addbuddy,"<account>"`, `…,deletebuddy,"<account>"` and `GraalEngine,pmserverplayers,"<server>"`. As a fan client it shows what servers accepted, not what the official client sends | [bin] (tools/small-utilities-2026-11-14.md#graal-messenger) |
| Graal Sound Fix (2010) | a Java button that finds `game_config.txt` in the usual install folders and flips `tryloadsoundson64bit=true\|false`, a 5.x and 6.x Windows client option | [bin][src] (tools/small-utilities-2026-11-14.md#graal-sound-fix) |
| default character and theme icon DLLs (1999) | 16-bit resource libraries: 29 icons (the 28 default characters and the Graal icon) and 5 theme icons; no code | [bin] (tools/small-utilities-2026-11-14.md#icon-dlls) |
| apcalc | a VB6 AP calculator: minutes to 100 AP and to healing at 40 AP, at 30, 90, 300, 600 and 1200 s per point for the bands 0–19 to 80–99 (43,800 s from 0); the same rates as the server defaults of → §4.4 | [bin] (tools/small-utilities-2026-11-14.md#apcalc) |
| Guild Manager 1.4 (2003) | a VB6 offline editor of a guild member list (`account:nickname` lines saved as `.txt`); no server traffic | [bin][inf] (tools/small-utilities-2026-11-14.md#guild-manager) |
| guildcode and Guild Maker (1999) | the 1999 `.code` writer for `guildname.code` and `reg.code`, two DES-variant halves keyed `AXBORG15` and `VERGRAAL` (the DES wrapper → §3.7) | [bin] (tools/small-utilities-2026-11-14.md#guildcode-and-guild-maker) |
| START-HUB (2019) | a `GLEVNW01` starting room of 21 NPCs and 12 signs that hand out weapons and looks; a GS1 sample, not a program | [file] (tools/small-utilities-2026-11-14.md#start-hub) |

Recovered server binaries, described in Part V [bin] (recovered-drive-tools/ghidra-analysis/gserver13/SUMMARY.md):

| Binary | Notes | Source |
| --- | --- | --- |
| `gserver13` (Linux, Dec 1999) | unstripped; account parse, level enter and update, guild verify, IP bans (→ §5.1) | [bin] (recovered-drive-tools/ghidra-analysis/gserver13/SUMMARY.md) |
| `gserver` (Linux) and `gserver.exe` (Win32), about June 2002 | the same classic server with source beside it: NW level load, RC player props, MySQL accounts | [bin] (recovered-drive-tools/ghidra-analysis/gserver-linux/SUMMARY.md); [bin] (recovered-drive-tools/ghidra-analysis/gserver-win/SUMMARY.md); [bin] (recovered-drive-tools/ghidra-analysis/gserver_pe_GServersource/SUMMARY.md) |
| Matriark `gserver` (pack labelled 1.39) | stripped static build with database accounts, guilds, RC and NC sessions and leaderboard queries; the pack's bug note says head, shield and sword path checks disagree with the paths used when sending level files | [bin][doc] (recovered-drive-tools/ghidra-analysis/Matriark_gserver/SUMMARY.md) |
