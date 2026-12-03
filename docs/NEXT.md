# Next work (ordered)

One change per branch and PR. Verify `origin/main` and the open PR list before
starting; do not stack on unmerged PRs. Skip items that say "Squirrel decides" or
that need missing Squirrel-only files; take the next task. Binding rules live in
`AGENTS.md` and `.cursor/rules/graal-analysis.mdc`.

Done-checks also require: leak check clean, `INDEX.md` updated, matching
open-point closed.

macOS CI is paused until the polish stage.

Every open gap, including the boxes below, is also on the [research gap board](gap-board.md), with a kind, a place to run it and a claim column. Lab work follows the board's per-VM queue.

## Tasks

### Merged static follow-ups — 2026-11-22

These checks credit the named merged notes and manual carry, not whole research-gap closures or release acceptance. The wider research tracks remain open in [#370](https://github.com/squirelworks/Graal_analysis/issues/370) and the manual roadmap in [#191](https://github.com/squirelworks/Graal_analysis/issues/191).

- [x] **Follow selected saved wait results statically.** [#795](https://github.com/squirelworks/Graal_analysis/pull/795) and [#796](https://github.com/squirelworks/Graal_analysis/pull/796), [source](../client-internals/gs2-wait-results-2026-11-22.md): selected creation, deadline mutation and conditional numeric restoration. G304/G088 remain partial; executed public returns, cancellation, lifetime and wider build coverage remain open.
- [x] **Trace ordinary joined-function lookup in three selected inputs.** [#797](https://github.com/squirelworks/Graal_analysis/pull/797), [source](../client-internals/gs2-joined-function-lookup-2026-11-22.md): distinguish older adjusted integer entries from later receiver/function-object lookup. G090 remains partial; complete join/collision policy, Linux attachment writer and runtime acceptance remain open.
- [x] **Trace selected event-handler case comparisons.** [#798](https://github.com/squirelworks/Graal_analysis/pull/798), [source](../client-internals/gs2-event-handler-case-2026-11-22.md): event-specific consumers and Linux ASCII registration/query matching. G087 remains partial; Windows helper-state, other builds and the source/runtime matrix remain open.
- [x] **Bind selected r6 bridge stack/result-use interfaces.** [#799](https://github.com/squirelworks/Graal_analysis/pull/799), [source](../client-internals/linux-420-native-object-bridge.md#selected-stack-interfaces-2026-11-22): three-word creation interface and separate one-/three-word byte-result adapters. G115 remains partial; optional target, complete ABI, ownership/lifetime, initializer execution and actual 3D acceptance remain open.
- [x] **Read selected January 17 level/gmap parser paths.** [#800](https://github.com/squirelworks/Graal_analysis/pull/800), [source](../client-internals/linux-420r8-string-floor.md#selected-january-17-parser-bodies): exact level headers/BOARD writes and gmap key/LEVELNAMES paths extend the string floor. G121 remains partial; January 15, remaining grammar, callers, safety, terrain/rendering and native runtime remain open.
- [ ] Complete those wider acceptance gates in the linked topical notes. Own-VM implementation tests do not substitute for original-client research, and documentation CI does not establish native runtime acceptance.

- [x] **Carry the 2026-11-16 status notes into the manual.** ~~Twenty research-list status notes were `pending` in the source map.~~ Pointer rows in §2.3.5.1, §2.4.3, §2.5.6, §2.5.7, §2.5.13, §2.6.6, §2.7.3 and §2.7.10, and status rows in App. E#4, #13, #308, #311, #312, #314, #318, #323, #420, #421, #422 and #425. Each note's own open checklist stays the place to tick its labs.

- [x] **v7 Worlds builds and connector in the manual.** ~~Fold the nine pending v7 notes (#463, #466, #623, the Unity 6000 unpack and the live connector capture) into Part I and §2.10.~~ Manual §1.8.10 (builds, identity, unpack and names, start-up and date gate) and §2.10.7 (connector); App. E#615, E#616. Static and earlier lab evidence only; no new run.
  - [x] ~~Read the engine's quit call sites and the caller of its calendar function in the unpacked Unity 6000 engine: the boot-quit reason and the baked date.~~ Done in #629: a 180-day window after a per-release reference date, dormant in 610; instant-quit reason `QuitInstant` (§1.8.10, E#615). A boundary-date boot of 614 is the remaining live check.
  - [x] ~~Decrypted v7 connector script, game host/port and login (E#616); needs a client with a replaced public key.~~ **Answered 2026-11-24 (G156):** stock v7 trust-anchor swap is a **NO-GO** ([v7-connector-trust-anchor.md](../protocol/v7-connector-trust-anchor.md)); packed Themida verify matches the 6.113 wall, and held unpacked dumps are analysis-only. Production plaintext / host/port / login stay Maybe never under G028 residuals (payload cipher / plaintext / `?p=` DES key untouched here). Partial earlier: RSA container block signature-only in `protocol/v7-connector-payload-cipher.md`.

- [x] **Offline level-editor teardown (#619).** ~~Assimilator batch / tiledef type 4 / GraalEditor BOARD.~~ Notes on [#621](https://github.com/squirelworks/Graal_analysis/pull/621); E#600 writer settled (base64); type-4 consumer remains E#614; optional Save As confirm open.

- [x] **Gmap terrain stock LCG / height roles.** ~~Delphi LCG in TerrainGenerator.exe; HEIGHTMAP vs RANDOMSEEDS.~~ [Note](../tools/generators-222/gmap-terrain-stock-2026-11-16.md).

- [x] **GS2 fold 241 checklist.** ~~Stock 6.00 makes it; open repro does not fuse it.~~ [Note](../protocol/gs2-fold-241-2026-11-16.md).

- [x] **Tile types / `pics1` packing.** ~~No client `tiletypes0.dat`; strip packing; picso high-id OOB.~~ [Note](../formats/tile-types-pics1-packing-2026-11-16.md).

- [x] **GS2 opcode table across builds (#370 item 3).** ~~One byte table, client names, case sets per build, events.~~ [Table](../protocol/gs2-opcode-table.md); [events](../client-internals/gs2-engine-event-names.md).
  - [ ] ~~Linux 6.x x86~~ (done 11-19: same 167) and ARM-only Android dispatchers; who emits Linux-only 164; per-call-site event firing.
- [x] **GS2 segment-1 GS1 event mask.** ~~Official zeros; stock needEvent; bit27 absent on 4.x/5.x.~~ [Note](../protocol/gs2-seg1-event-mask-2026-11-16.md).

- [x] **RC2-line session behaviour (stock).** ~~IRC after signature; no 194→prop35+location; GUI≠140; GSERV024/025.~~ [Note](../protocol/rc2-sessions-stock-2026-11-16.md).

- [x] **GS2 value-semantics vs third-party claims.** ~~100k/ontimeout and waitfor-stub rejected; tolerance/div0 match.~~ [Note](../client-internals/gs2-value-semantics-stock-2026-11-16.md).

- [x] **`.nw` layer / tileset extensions (5.00r7).** ~~No TILESET; no trailing object-layer; BOARD layers >1 honoured.~~ [Note](../protocol/nw-layer-ext-500r7-2026-11-16.md).

- [x] **GR-V1.05 upper-layer empty tiles.** ~~Disk 4095 / RAM −1; no equality-skip found; sample hunt limits.~~ [Note](../formats/gr-v105-empty-tiles-2026-11-16.md).
- [x] **GR-V1.05 fuzz levels and PLO_BOARDLAYER (107).** ~~Raw header, LE tiles, layers 0–255, 4095 draws, 0xFFFF empty; lab gserver 1.05 skew and two crashes.~~ [Note](../formats/gr-v105-fuzz-2026-11-19.md).

- [x] **Official GS2 function-only image shape.** ~~All 19 start with jump-past-end; PG1 live fixtures still open.~~ [Note](../protocol/gs2-official-function-only-shape-2026-11-16.md).

- [x] **Official GS2 trailing newline scan.** ~~0/660 trailing `0x0A`; stock readers ignore.~~ [Note](../protocol/gs2-official-trailer-scan-2026-11-16.md).

- [x] **Official GS2 variable-cache deepen (full 19).** ~~45/46/47/190 counts, temp.* slots, dense indices; five-use rule still open.~~ [Note](../protocol/gs2-official-varcache-19-2026-11-16.md).

- [x] **Official GS2 segment-2 order (full 19).** ~~Dotted names last; dense slots; hash-bucket order refuted.~~ [Note](../protocol/gs2-official-functable-order-2026-11-16.md).

- [x] **Official GS2 jump/narrow/return residual.** ~~Consistent with no jump→uncond leftovers; 18/660 lack final return; pass existence open.~~ [Note](../protocol/gs2-official-jump-narrow-returns-2026-11-16.md).

- [x] **Official GS2 strings Latin-1 (one sample).** ~~`0xE7` ç in seg3; ANSI/ACP client path; live glyph open.~~ [Note](../protocol/gs2-official-strings-latin1-2026-11-16.md).

- [x] **GRESCR01 key words / weak-DES sample.** ~~Unpack + top digit closed; 756 distinct, 0 weak; mint reject still open.~~ [Note](../formats/grescr-key-words-2026-11-16.md).

- [x] **Gen-6 S→C `0xfc` PKCS#1 padding.** ~~Type-2 EM closed on stock server→client blocks; C2S still open.~~ [Note](../protocol/gen6-s2c-pkcs-padding-2026-11-16.md).

- [x] **Graal3D research resume (status index).** ~~Re-open Part IX / avenue #5 after the overnight freeze.~~ Settled vs open for `GR3DV002` + `GR3DV003`; stale far-plane index lines corrected; live `d3drm` / beta lab still open. [Note](../graal3d/research-status-2026-11-16.md).

- [x] **NPC GS2 gmap re-entry (status).** ~~Survive or restart?~~ Seihai restarts; real-client lab open. [Note](../protocol/npc-gmap-reentry-status.md); gap #22.

- [x] **NC write ops (status).** ~~Attribute/class/weapon write layouts?~~ Layouts settled 2026-11-24 via ncprobe write fixtures (prop order / clear-vs-leave / class+weapon length forms); local-NPC list after 114 still open. [Note](../protocol/nc-write-ops-status.md); gap #40.

- [x] **Carry/throw / shoot (status).** ~~Layouts?~~ SHOOT path settled for 5.x/6.x; throw and HITOBJECTS need capture. [Note](../protocol/carry-shoot-hit-status.md); gap #26.

- [x] **Non-local level warp (status).** ~~Wire when link targets absent level?~~ Gmap hang known; plain `.nw` lab open. [Note](../protocol/nonlocal-level-warp-status.md); gap #15.

- [x] **2.x link probe / BIGMAP (status).** ~~Probe offsets / 171 / entry save?~~ 2.05 edge rules known; 2.22 S+L open. [Note](../protocol/link-probe-bigmap-status.md); gap #34; E#308/E#314.

- [x] **5.12 FILESENDFAILED uniqueness (status).** ~~One 30 per missing image?~~ Layout + 2.05 settle settled; 5.12 count lab open. [Note](../protocol/filesendfailed-512-status.md); gap #37.

- [x] **RC props tail / 76 byte / PLO 124 (status).** ~~Which count is flags?~~ Tail shape and 124 discard settled; counts + 76 byte + 124 layout still need lab/S. [Note](../protocol/rc-props-flags-status.md); gap #42; E#420/E#421.

- [x] **G158 Remote Control coverage.** ~~Complete the umbrella harness and recorded coverage tasks.~~ [Coverage results](../protocol/rc-fuzz-2026-11-19.md). The remaining display checks are tracked under G159 and G298.
  - [x] ~~`rc2004` (2004 Delphi, gen 5) `rc-core`; `rc3` (2015, gen 5) `rc-core` + `rc-widths`.~~ No crash, no desync on either. [Note](../protocol/rc-fuzz-2026-11-19.md).
  - [x] ~~A readable window for the width canary (Wine virtual desktop).~~ Partial 2026-11-23: rc2004 paints under a Wine virtual desktop and takes `rc-widths` without crash (`Players:` 0→1); rc3 title shows but the client area stays black; CAN01–06 nickname scoring still needs the Player List open. [Note](../protocol/rc-fuzz-2026-11-19.md#width-canary-follow-up-2026-11-23).
  - [x] ~~`rc205` (RC2 2.05) — Wine/GTK Pango / missing i386 GTK2.~~ Native Linux `GSERV025` (2006/01/20, `RC_NATIVE=1`) runs after i386 GTK2 + gtksourceview1 on the lab image (2026-11-24); `rc-widths` no crash/disconnect, `Players:` 0→1. Wine/GTK Pango for the Windows build unchanged. CAN nickname cell still needs Player List (G159). [Note](../protocol/rc-fuzz-2026-11-19.md#width-canary-follow-up-2026-11-23).
  - [x] ~~`rcpre` (pre-2002 gen-2, rc8212001 / GSERV022) `rc-core`.~~ gen-2 login detection confirmed on a real client; no crash/desync. [Note](../protocol/rc-fuzz-2026-11-19.md).
  - [x] ~~RC-embedded NC socket (2002/05/02 RC, GSERV023 + NCL11012) via ncprobe.~~ NC login accepted, 45 packets injected, no crash. [Note](../protocol/rc-fuzz-2026-11-19.md). The first runs saw no `PLO 79` back for `PLI_NPCSERVERQUERY` (94); traced to a harness bug, **not** a GServer-v2 bug — `runrc.sh` set `ADMINRIGHTS` where the flat-file loader reads `LOCALRIGHTS`, so the account lacked the NPC-Control right and `sendNCLoginToPlayer` dropped it. Fixed in `runrc.sh`; with `LOCALRIGHTS` set the server answers 94 with 79 natively. No gsv2 issue to file.

- [x] **Publish NRY identity findings F01–F03 (#53).** ~~5.12-untouched=5.00r7; 2.1.x GLEVNW01/170–177/controlnpc; 1.x VERGRAAL vs no-listserver 1.39.~~ [Index](../version-profiles/nry-identity-f01-f03.md).

- [x] **PLO 108 sub 1 / 168 focus status (#43).** ~~Who reads sub 1; is 168 login done?~~ 168 = one-shot flag (name medium); sub 1 no visible effect on 6.03r7 (#254 lab); reader still open. [Note](../protocol/plo108-168-focus-status.md).

- [x] **Scripted weapons on 5.00r7 / 5.12 (#5 status).** ~~Classic 193/132/133 vs modern 197/140; both handled on transitional 5.x.~~ [Note](../protocol/scripted-weapons-5x-status.md). Stock path choice / #55 / C6 still open.

- [x] **v4 GUI after server-warp (#56 / C5).** ~~Status: Others Work lead that Login GUI survives 178 unless hidden.~~ [Note](../protocol/v4-gui-survive-serverwarp.md). Loopback stock 4.20r8 confirm still open.

- [x] **1.41r1 `.nw` / gmap load (static).** ~~String scan only?~~ `GLEVNW01` present, no `GRMAP001`; live load still open. [Note](../client-internals/141r1-nw-gmap-status.md).

- [x] **Large-file thresholds on focus builds (#10).** ~~Consolidate 64000 / 32000 / LARGEFILE\* ladder and per-focus token-table behaviour.~~ [Note](../protocol/large-file-thresholds-focus.md). Discriminating ~300 KB push per focus still open.

- [x] **v4 Login account contract (C4 status).** ~~Consolidate 4.x typed-account Login vs 5.x/6.x guest-first.~~ [Note](../protocol/v4-login-account-contract.md). Stock 4.20r8 UI dialog / script-API rows still open (Others Work leads).

- [x] **1.41 rev 1 list reply / silent-list timer.** ~~Is `silent_list_after_ms` original, and how does 1.41r1 read ids 1 and 2?~~ Client sends nothing; id 1 = extra row, id 2 ignored (≠ RC); timer is a lab/seihai accommodation; 2001 listserver timing still unobserved. [Note](../protocol/listserver-141r1-silent-list.md).

- [x] **How 1.39 gets online (list vs direct).** ~~Does 1.39 have a listserver path?~~ No: connect dialog only; list support starts at 1.41r1. [Note](../client-internals/how-139-gets-online.md).

- [x] **Player-prop parsers 5.00r7 / 5.12 (#6 status).** ~~Case sets settled in v5-props (+82 only vs 4.x); value widths and P4–P6 leads open.~~ [Note](../protocol/player-props-5x-status.md).

- [x] **Ids sent by 5.12; 2.31 id-44 (#17 status).** ~~2.31 S→C 44 dropped / C→S 44 kept; 5.12 send set now complete (G255, 61 ids); E#4 id 11 settled static on 5.00r7.~~ [Note](../protocol/ids-sent-512-status.md).
  - [x] ~~Reconcile the 5.00r7 wrapper list with its separately traced throw path and published two-throw lab.~~ G257 editorial complete; G256 retains the controlled 5.12 comparison, and G255's genuine-engine send-code census is done ([note](../protocol/ids-sent-512-status.md#full-send-sets-500r7-and-genuine-512-g255-2026-11-25)).

- [x] **Update packages after login (status).** ~~159 / 47 / .gupd beyond base?~~ Wire ids and GServer-v2 chain settled; client 159 layout + seihai handlers open. [Note](../protocol/update-packages-focus-status.md); gap #28.

- [x] **Gmap neighbour framing classic 2.x (status).** ~~Does classic path overwrite?~~ Static settled; 2×2 lab open. [Note](../protocol/gmap-neighbour-classic-status.md); E#13; gap #14.

- [x] **2.22 login default-file checks (status).** ~~Full vs empty folder?~~ First-wave 23/34 in second C→S frame settled; full set after answers still open. [Note](../protocol/222-login-default-files.md); #245.

- [x] **`PLI_ENTERLEVEL` on focus 5.x / 6.037 (status).** ~~Which builds send 46?~~ 6.03r7 yes (as 2.31); 5.00r7/5.12 unread; no dedicated reply known. [Note](../protocol/enterlevel-focus-builds.md).

- [x] **2.22 inferred-from-2.1 inventory (#9).** ~~List settled vs still-open / era-carried profile cells.~~ [Note](../version-profiles/222-inferred-from-21-inventory.md). Static re-tag of unmatched PLI and defaults.gen5 footnotes still open.

- [x] **RC text escaping (status).** ~~Original backslash/empty-field GET/SET?~~ Trailing empties settled; escaped-`\\` deferred to server profiles (seihai-rc#56); original RC2/RC3 S open. [Note](../protocol/rc-text-escaping-status.md); gap #41.

- [x] **Gen-5 cipher step for 5.12 and 5.00r7 (E#2).** ~~Prefer Claim A (round-down on short compressed frames) for Windows 5.12.~~ [Note](../protocol/gen5-cipher-step-5x.md). 5.00r7 codec read 2026-11-24: round-down too, both directions (G252/G254).

- [x] **Pre-gmap clients in a gmap world.** ~~How did original servers present gmaps to builds without gmaps?~~ Client limits settled for 1.39 (no `.nw`/gmap); period server behaviour unobserved; seihai linked-level output still open. [Note](../protocol/pre-gmap-in-gmap-world.md).

- [x] **Codify Wine + base-asset fidelity for 4.x–6.x labs.** ~~Wine black / no-draw on 5.24r4 and 6.03r7 was missing 2.22-folder base assets (`pics1.png`, …), not a client/gserver gap.~~ [Policy](../client-internals/v5v6-expiry-and-black-screen.md#wine-fidelity-policy-2026-11-16); owner 2026-11-16. Prefer real Windows for input/OpenGL edge cases.

- [x] **Reconcile earliest networking build by build.** ~~Separate original relay/GSERV behavior, cross-build runs and reproduction implementation.~~ [Canonical map](../protocol/relay-1998.md#earliest-networking-capability-map); manual §2.3.1.5. Existing native-program evidence is retained with Wine/proxy interventions; no new run is claimed.
  - [ ] Validate Zelda Online 2 native board replay/re-entry and the order-dependent local-timestamp leader comparison; source-only `B`/`T` contract in [the existing precursor note](../client-internals/zelda-online-1998.md#board-changes-and-a-joining-players-state).
  - [ ] Resolve exact 1.28 peer UDP endpoint carriage and separately authenticate retained archive provenance; matching bytes alone settle neither.

- [x] **Show every applicable token-evidence category (#532).** ~~Keep compact ordered signatures and structured source/dependency/conflict records in the canonical catalogue and generated views.~~ [Generation/schema](../tools/token-map/README.md), [beta4 comparison](../tools/token-map/beta4-comparison.md). No source count, sibling promotion or drop-in allow-list compatibility is inferred.

- [x] **Capture exact ver10 native list/game entry and wire identity.** ~~Record the first login frame and qualify the reply observations.~~ [Lab finding](../client-internals/graal2002-and-140-builds.md#native-ver10-listgame-entry-and-first-wire-frame); canonical catalogue upgrades only ver10.
  - [ ] Complete the first player-properties discriminator; bounded no-later-chunk observations and a timer-confounded arm do not settle gate sufficiency.
- [x] **Resolve the public 2.1.0.0 map destinations and resource guards.** ~~Follow 171/172 to distinct state, loaders and text-resolution commit/preserve paths.~~ [Study](../client-internals/graal2002-and-140-builds.md#public-171172-destination-and-resource-guards); manual §2.5.2.2.
  - [ ] Establish exact coordinate rounding and original-client display/request completion; keep other builds separate.
- [x] **Bound the selected Windows 2.22 control PM paths.** ~~Trace named composer actions and selected receive destinations.~~ [Static finding](../protocol/windows-222-pm-static.md); manual §2.8.7. Remote-roster trigger, accepted identity-creation reply and visible result remain open in App. E#613.

- [x] **Bound the developer generator's selected static path.** ~~Follow the form handler through colour selection and the serializer branch.~~ [Path](../tools/classic-tools/developer-component-2001.md#selected-static-generation-path), manual §11.3.4. Red-tree tile/stamp mapping, existing-level name preservation, MNG decoding and native output remain open.

- [x] **Bound the inspected reconstructed Windows 6.002 lifecycle/pump path.** ~~Connect argument flow, option parsing, initialization/tick/teardown and the shared quit flag.~~ [Study](../client-internals/engine-600r2.md#reconstructed-lifecycle-and-message-pump-boundary); manual §1.8.7.
  - [ ] Authenticate original startup and API bindings, join the redirected setup edge to window creation/play and observe loaded modules separately.

- [x] **Bound the inspected Windows 5.30r3 native window/object path.** ~~Read class registration, window creation, stored-handle routing and default fallback in the reconstructed input.~~ [Study](../torque/engine-530r3.md#native-window-and-object-message-boundary); manual §10.1.6.
  - [ ] Authenticate the reconstruction, verify the mixed API bindings and connect callers through engine initialization to play; original runtime module behavior remains separate.

- [x] **Record the inspected Mac 6.004 and 6.015 architecture boundary.** ~~Compare their three slices and per-slice declared framework dependencies.~~ [Study](../client-internals/mac-6004-6015-slices.md); manual §1.8.7. Token observations remain selected-slice evidence, with no Windows module-boundary inference.
  - [x] ~~Observe Mac 6.015 Lion guest process/window (white content area).~~ [Lab](../version-profiles/lab-mac-v6-6015-lion-2026-11-16.md). Selected-slice entry→game-loop and a first rendered frame remain open; Mac 6.037 artifact absent from Share.
  - [ ] Trace selected-slice entry through application/window initialization to the game loop; re-test with OpenGL-capable guest display for a first frame.
- [x] **Document 6.037 guest login loop status (C7–C9).** ~~Guest-first, compiled Login hosts, named-login lab settled; form/script gotchas unconfirmed.~~ [Note](../client-internals/6037-guest-login-loop.md). Win 6.03r7 loopback checklist remains open.

- [x] **Document 6.1.1.3 / `GNP1905C` connector-path status (#510 / #397 / research #44).** ~~Post-hello RC4-from-287, per-direction keys, `EILLLT`, conf.gs fetch and 6.037≠6.113 contrast settled from existing notes; do not re-chase the cipher.~~ [Note](../protocol/v6113-status.md), [2026-11-19 lab](../protocol/v6113-login-lab-2026-11-19.md). The stock-client trust-anchor swap is now ruled out (packer virtualizes verify); clean-room `SEI00001` login runs end to end. Still open: authentic first-hop login/list path, post-decrypt Login replies (6.113-vs-6.037 reply contract **not** established), login-step args, `?p=` binding, `GNP1905C` catalogue gap in `gs2lib`, 7.x script delta.
- [x] **Record Windows 6.113 live connector still-served + prop wire/slot join.** ~~Stock client caches `GRESCR01` `StartScript_Connector` before Login; wire 9→`setplayerprops`.~~ [Live](../protocol/v6113-live-connector-2026-11-16.md), [handlers/props](../protocol/v6113-receive-handlers-props.md). Loopback harness and Login reply contract remain open.
- [x] **Publish scrubbed Windows 6.113 live handshake reconfirm (2026-11-16).** ~~Clear `GNP1905C` + zlib `EILLLT`/`0xfd`, RC4-from-287, three answered `HOST:14900` sessions + unanswered SYN; stayed on 14900 after Login; no keys.~~ [Note](../protocol/v6113-live-handshake-2026-11-16.md). Keys, decrypts and loopback harness remain open.

- [x] **Identify the 2001 developer component.** ~~Separate package and executable versions and carry its bounded help/interface findings.~~ [Note](../tools/classic-tools/developer-component-2001.md), manual §11.3.4. Generator action, red-tree implementation, writer choice and exact editor grammar remain open in the note.

- [x] **Make every known version-token association easy to find.** ~~Keep one canonical catalogue and generate a role-qualified token-first map and TSV, with prominent README/manual/protocol/profile links.~~ [Map](../VERSION-TOKENS.md), [canonical source](../client-internals/version-token-catalogue.md), [generation checks](../tools/token-map/README.md). Dated published-source coverage is explicit; unknowns and shared-token evidence remain separate.
  - [ ] Resolve the catalogue's remaining client identities and connector production tokens from actual evidence; consumer registry omissions do not authorize guessed associations or feature profiles.

- [x] **Bound exact ver10 list entry and selected-row joining.** ~~Trace the fixed list endpoint, connection initializer and selected game endpoint fields.~~ [Static finding](../client-internals/graal2002-and-140-builds.md#ver10-list-entry-and-connection-boundary); manual §6.1.4/App. E#15. This does not establish runtime entry or whole-program absence of alternative routes.
  - [x] ~~Record the two bounded local-entry attempts.~~ [Qualified negatives](../client-internals/graal2002-and-140-builds.md#two-bounded-local-entry-attempts): neither reached the first-update reply arms; synthetic fixture checks do not supply original-client acceptance.
  - [ ] Complete the original-client reply-arm discriminator in App. E#15; exact native list/game entry is now observed with qualified mixed supporting DATA.

- [x] **Carry the inspected Windows 4.04r2 component map into the manual.** ~~Separate carrier/shell, mapped engines and audio from release-lineage and runtime claims.~~ [Study](../client-internals/windows-404r2-components.md); manual §1.8.5 and §10.1.11.
  - [ ] Resolve release dating, map the engine RTTI classes and inspect shell forms/event handlers within the study's evidence limits.

- [x] **Carry the Linux 3.04 static build/dependency evidence into the manual.** ~~Separate explicit FMOD/SDL linkage, runtime graphics loading and compiler metadata from runtime compatibility.~~ [Study](../client-internals/linux-304-executable-build.md); manual §1.8.4 and §10.1.10.
  - [ ] Establish the voice-codec consumer and OpenAL-layer reachability; missing identifying strings do not establish absent codecs.

- [x] **Carry the Mac 6.11r1 named-send scope into the manual.** ~~Separate 52 matched slots and two inspected entry tests from unconfirmed writer/table-population paths.~~ [Study](../client-internals/mac-611r1-send-slots.md); manual §1.8.7 and §2.4.13.
  - [ ] Resolve the four unmatched mappings, ordinary-send payload path and Mac script-side table population before treating this as a complete outgoing contract.

- [x] **Carry the later Windows launcher identity boundary into the manual.** ~~Keep the relabelled 5.00r7 pair separate from genuine 5.12 engine evidence.~~ [Study](../client-internals/launchers-420r8-500r7-512.md); manual §1.8.9 and §2.3.5.
  - [x] ~~Compare genuine 5.12 and 5.00r7 per-property value widths; matching case sets do not settle them.~~ Same widths in all four streams; NPC script (1) is dropped by 5.12 except the sparring-zone marker ([note](../protocol/player-props-5x-status.md#genuine-512-has-the-same-widths-g173--g098-2026-11-25)).

- [x] **Carry the measured Linux 6.03r7 item behavior into the manual.** ~~Separate input packets, corrected idle-VM timing and screen effects from server replies.~~ [Study](../client-internals/items-603r7-black-box.md); manual §4.5.8, App. E#327.
  - [x] ~~Identify the missing chest art in the checked Linux 6.03r7 scene.~~ [Existing lab follow-up](../protocol/lab-appe-hostb-2026-11-20.md#603r7-chest-art-and-menu-e327) identifies the served closed/open images and the unskinned menu baseline.
  - [ ] Deliver a scripted skin and observe its effect on the orange menu rectangle; the published follow-up did not deliver one (App. E#327).
- [x] **Establish direct symbolic GANI placement context.** ~~Separate ANI PARAM1 references from SPRITE sheet tokens in the inspected mobile resources.~~ [File evidence](../formats/ios-gani-param1-placements.md); manual §3.3.8. Two shared forms, not a native playback test.
  - [x] ~~Reconcile uppercase `PARAM1` preservation and fallback in the named consumers (G231).~~ [Current source and test audit](../formats/ios-gani-param1-placements.md#consumer-reconciliation-2026-11-21); native resolution remains open.
  - [ ] Establish native resolution separately; coordinate/slot/case acceptance and playback remain open in the [same study](../formats/ios-gani-param1-placements.md#limits-and-next-questions).

- [x] **Carry the measured Linux/Windows 6.03r7 HUD into the manual.** ~~Separate fixed art/layout, font availability and captured transitions.~~ [Study](../client-internals/hud-603r7-black-box.md); manual §4.6.9, App. E#326.
  - [ ] Resolve the sword crop, other-size Windows text positions and Windows current-clock check (App. E#326); this carry adds no new lab run.
- [x] **Add exact 1.40 registered words to the machine-readable matrix.** ~~Carry its 125-name scan and fourteen earlier first-observed bounds.~~ [68-build matrix](../npc-library/gs1-commands-by-version.md); executor behavior remains separate.

- [x] **Carry the later sound-file survey into the manual.** ~~Separate backend names, file contents and script-help observations from playback acceptance.~~ [Study](../client-internals/sound-files-6x.md); manual §3.10.5, §4.7.5 and App. E#325.
  - [ ] Reconcile the reported 255 WAVs with both subtotals of 254, and establish exact-build playback separately (App. E#325).

- [x] **Add the six exact Graal 2002 inputs to the GS1 matrix.** ~~Rescan their registered command names and preserve the existing columns.~~ [67-build matrix](../npc-library/gs1-commands-by-version.md); runtime executors and full PLI sets remain separate questions.

- [x] **Carry the 2.3-labelled package identity comparison into the manual.** ~~Separate the matching 2.31 client from the mixed companion tools.~~ [Existing study](../client-internals/graal-2.3-unpacked-package.md); manual §1.8.3. File identity does not supply a distinct original 2.3 client or validate its inferred profile.
  - [ ] Establish original 2.3 identity and exact-build behavior separately; a repack label or matching community executable cannot settle the missing input.

- [x] **Trace exact ver10 initial property construction and its receive-side gate.** [Static trace](../client-internals/graal2002-and-140-builds.md#ver10-initial-player-properties-update-2026-11-15); manual §2.4/§2.6. This does not establish a native first packet.
  - [ ] Validate the first emitted update on the normal interactive Windows client with the discriminators in App. E#15.

- [x] **Carry the existing Graal 2002 and 1.40 static study into the manual.** ~~Separate exact input identity, token evidence, command dating and receive routes.~~ [Study](../client-internals/graal2002-and-140-builds.md); §1.1.5, §2.3.3.1, §2.5.2.1, §8.2.7.2 and App. C/E. This is manual carry, not completion of exact-build login or client teardown.
  - [ ] Resolve the exact-input login, default-route effects and outgoing-id follow-ups in App. E#15; token/command-table matches alone do not settle them.

- [x] **Publish the bounded Classic+ 1.13 construction study.** ~~Corroborate the known token and carry the selected caller/helper observations.~~ [Note](../client-internals/classic-113-login-construction.md); manual §2.3.9 and App. E#16. This does not complete mobile login or an iOS version profile.
  - [x] ~~Inspect the selected prefix and direct copy helpers.~~ [Static follow-up](../client-internals/classic-113-login-construction.md#prefix-and-copy-helper-follow-up) establishes low-byte prefix construction and the selected long-path byte-copy count; manual §2.3.9/App. E#16 preserve remaining limits.
  - [ ] Resolve the short-path object append/full codec, getter identities, vector format, lower sender/trigger and exact-input receive/native acceptance before implementing a mobile wire layout.

- [x] **Qualify the shipped mobile GANI movie sample and actor-kind carry.** ~~Correct the blanket no-saved-movie claim and carry the observed boolean spellings and serialized actor form.~~ [Source](../tools/graalshop.md#shipped-movie-sample-and-remaining-limits); manual §3.3.2/§3.3.6. Saved movie existence was already reported; this does not establish playback or a producing editor.
  - [ ] Reconcile the exact editor inputs behind the conflicting 2002/2006 movie-support attributions (App. E#612); establish indexed CHAR-key spelling, coordinate units and native timing separately.

- [x] **Bound the 1.41 rev 1 program-check error binding difference.** ~~Compare the form event and method-table targets in the same-version copies.~~ [Static result](../client-internals/early-windows-callback-variants.md): handler-body entry versus the same body's final return; this does not complete the five-client comparison.
  - [ ] Establish the event trigger, handler helper effects and variant lineage; retain the per-client next questions in the note until independently answered.
- [x] **Carry the bounded verifier and standalone NC studies into the manual.** ~~Reconcile the reviewed static findings and their limits.~~ Verifier comparison in §3.5.5.1 and E#103; NC action in §7.3.4 and E#425. This does not complete whole-build teardown or resolve native acceptance.

- [x] **Bound the Windows 2.22-labelled verifier variant difference.** ~~Locate the four changed code sites and distinguish them from the earlier control patch.~~ [Static comparison](../formats/windows-222-verifier-variants.md); broader control differences and startup effects remain open there.

- [x] **Fold in the 2026-11-13 research.** ~~Publish the findings that shipped in the Seihai repos as behaviour notes, with manual and App. C/E carries.~~
  - [x] ~~GS2 VM semantics by client version, 3.153 to 6.03r7.~~ [Note](../client-internals/gs2-vm-by-version.md); manual §8.4.9, App. C.8, E#209.
  - [x] ~~GS2 loader / VM quirks by version (compact table + 6.03r7 timer ceil).~~ [Note](../client-internals/gs2-vm-quirks-by-version.md); graded companion [gs2-vm-loader-diff.md](../client-internals/gs2-vm-loader-diff.md).
  - [x] ~~Strict GS2 quirk probes.~~ [Note](../npc-library/gs2-strict-probes-2026-11-13.md); manual §8.3.7.
  - [x] ~~GS1 per build: tables, statements, conditions, message codes.~~ [Note](../npc-library/gs1-per-build-2026-11-13.md); manual §8.2.11, App. C.5.
    - [x] ~~Message-code registry, the 1.41r1 set, bare `#5`/`#6`, `#v(##)`, and the flag named `1`.~~ [Note](../npc-library/gs1-message-codes-by-build.md); manual §8.2.12, E#203. `showimg2` is `RMRRR` and `savelog2` is `MS`.
  - [x] ~~Combat, baddy and lava rules, 1.21 to 2.31.~~ [Note](../client-internals/combat-baddy-tile-by-version.md); manual §4.3.3, §4.3.8, App. C.9, E#324.
  - [x] ~~Game rules of the 1999 servers.~~ [Note](../server-notes/gserver-1999-rules.md); manual §5.1.6, E#423.
  - [x] ~~Settle E#301: the 3.x, 4.x and 6.x cadence and GS1 `timeout` rounding.~~ [Note](../client-internals/update-cadence-3x-6x.md); manual §4.1.7, App. C.7.
  - [x] ~~Mac PowerPC 4.04r2 and 5.12 live logins (#399 item 3).~~ [Note](../version-profiles/lab-mac-ppc-404r2-512-2026-11-13.md); manual §1.2.2, §1.8.5, App. C.7.
  - [x] ~~The 5.x HUD no-PK icon and 99/99, and 5.x flag and built-in probes.~~ [Note](../client-internals/gs1-on-5x-hud-and-flags.md); manual §4.6.8.
  - [x] ~~Run `while (1)`, `##` in the 2.17 engine, and the 2.17 message codes in a populated context on real clients.~~ [Run](../live-runs/open-issues-2026-11-14/README.md#1-442-gs1-per-version); manual §8.2.12. A bare number is false in `while` and `for` on 1.33 to 2.31; `##` and the populated codes are recorded there.
  - [ ] Table events, flags, variables and functions per 1.x build.
  - [x] ~~Run the GS1 `timeout` sweep on 5.x, 6.x and the 1.x/2.x engines; time 6.03r7's script timer.~~ 1.33 to 2.31 and 5.00r7 done ([run](../live-runs/open-issues-2026-11-14/README.md#2a-gs1-timeout-sweep-offline-engines); manual §4.1.8: all round down, and 1.33's 0.15 is 2 steps). Linux 6.03r7 GS2 / lowered-GS1 timers **ceil** to 50 ms and fire sub-0.05 ([quirks](../client-internals/gs2-vm-quirks-by-version.md#linux-603r7-timer-lab); [cadence](../client-internals/update-cadence-3x-6x.md#603r7-gs2-timer-ceils-to-50-ms)).
  - [x] ~~Read the Mac 4.04r2/5.12 server-to-client handled-id sets.~~ The [static summary](../client-internals/mac-ppc-404-512/SUMMARY.md) records those named sets and a separate cipher read of the archive-labelled `G3D27076` input. These are static results, not discriminating captures or runtime acceptance.
  - [ ] Read the exact December Mac 4.20r6 (`G3D21126`) and Windows 4.04r2 engine frame-cipher step rules. The archive-labelled `G3D27076` study is a distinct scope in the [catalogue](../client-internals/version-token-catalogue.md); it does not settle the December input, and nearby Linux/Windows siblings do not settle Windows 4.04r2.
  - [ ] Client test harness (#398): run 4.20r8, 5.00r7, 5.12, 6.03r7 and 6.113 on the Windows lab desktop; 1.x to 2.31 are in `live-runs/client-harness-2026-11-13`; 5.00r7 partial (walk 4/4, sword 3/3; place-dependent actions not reached) in [the 2026-11-14 run](../live-runs/open-issues-2026-11-14/README.md#5-398-action-list-on-420r86113-partial-500r7-only) and manual §4.11.12.1.
    - 2026-11-18: 4.20r8, 5.00r7, 5.12, 5.24r4 and 6.03r7 logged in through a lab `Login` lobby on real Windows 10, drew the level and walked ([run](../live-runs/real-win10-2026-11-18/README.md), §2.3.6.4). Still open: the full action list on the fixture world, and 6.113 (signed connector).
    - 2026-11-19: the action list ran on Linux 6.03r7 (with an observer) and on real Windows 4.20r8 to 6.03r7 (§4.11.12.2). Spin and the glove chest are not client results; the rest is tracked in #652.
  - [x] ~~Rerun 5.12 Mac against a server whose version table knows the Mac tokens (#399).~~ [Note](../version-profiles/lab-mac-ppc-315-512-flags-2026-11-14.md): tileset sent, level draws; 3.153 and 5.12 send id 18 only for `client.` flags.
  - [x] ~~Settle E#324's static items (1.x packet hits, mode 7, the 2.17.1+ victim test, the respawn AP bands).~~ [Note](../client-internals/combat-baddy-tile-by-version.md#not-known) (#444); the live checks stay open.
  - [ ] Settle E#209 (opcode 54, `waitfor` timeout) and E#423 (1999 server open points).

- [ ] **Builds with no binary (#439).** Catalogue the client hunt and keep the no-binary profiles honest.
  - [x] ~~Catalogue the hunt's finds by token, grade and source.~~ [Token catalogue](../client-internals/version-token-catalogue.md) (#440, #446, #448, #450): 2.1.0.x, 1.40, 1.25, 1.27, 3.0, 3.01, 4.03.4, 4.11, 6.0.0.7 and 6.0.1.5 now have executables.
  - [x] ~~Mark the no-binary profiles as inferred in data, with a CI check.~~ `inferred = true` on 2.1 and 2.12 to 2.16 in [141-217.toml](../client-internals/version-profiles/141-217.toml) (2.3 already had it); [test_inferred.py](../client-internals/version-profiles/test_inferred.py) fails when a list-only (L) token's profile lacks the flag. seihai-core's `Basis::Inferred` rows match.
  - [ ] Still with no executable: 1.391, 2.12 to 2.16, 2.18 to 2.21, 2.3 and 4.02.11. Record the search for copies of the official downloads, including searches that found nothing.
  - [ ] Date each 2.1x feature to a token from `newfeatures200x.txt` and the GServer-v2 version branches.
    - [x] ~~Reconcile selected 2.14–2.16 release-note feature families with documentary token associations and the reference-server large-file gate.~~ [Attribution and limits](../client-internals/214-216-feature-evidence.md); earlier families, exact revision bindings and native behavior remain open.

- [x] **Inference ledger and stale prop cells (2026-11-13).** ~~List the manual's rows that rest on inference alone; correct App. C.1 cells that said "unmeasured" where a note already had the read.~~ [Ledger](../manual/inference-ledger.tsv) (52 rows, checked in CI); C.1 now carries the 1.21–1.32, 4.04r2/4.20r8 and 6.x prop reads.
  - [x] ~~Read the 5.00r7 and 5.12 prop parsers (the one era with no read), and find where 6.x parses the prop strings it stores.~~ [v5-props](../protocol/v5-props.md): 5.00r7, 5.12, 5.30r3 and 5.31r4 share 4.x's parsers plus 82; 6.x still parses natively (6.0.3.7 from the packet switch, 6.1.1.3 through `tclient_set*props`).
  - [x] ~~What 6.x own-prop 83 sets.~~ The gralat count in five bytes, same setter as 3 ([v5-props](../protocol/v5-props.md#83-a-wide-gralat-count)).
  - [x] ~~A wire check of the one-byte skip on a 6.x client, and a lab check of 83 above 2,097,151 on 6.03r7.~~ Done in #628 ([probe note](../protocol/probe-targets-2026-11-18.md#what-the-runs-show), §2.6.6): one-byte skip confirmed, values above 999,999,999 ignored, HUD shows seven digits.
  - [x] ~~The same probe on 4.20r8, 5.24r4 and 6.037 under Wine, the 0–90 self-prop width table, and a GS2 read-back of `player.rupees`.~~ Done except the Windows 6.037 width table ([read-back](../protocol/probe-targets-2026-11-18.md#gs2-read-back-of-playerrupees-g191-2026-11-25)): prop 3 reads back exactly on 4.20r8 and 5.24r4; 83 is ignored.
  - [x] ~~The 0–90 self-prop width table on Windows 6.037 under Wine.~~ [Done](../protocol/probe-targets-2026-11-18.md#windows-6037-under-wine-g191-close-out-2026-11-25): identical to Linux 6.03r7; prop 83 sets `player.rupees` on 6.037.
    - [x] ~~Record the separate Windows 5.12 `widths` payload scan under Wine.~~ [100 selected cases across widths and nonzero follow-ups](../protocol/probe-wine512-widths-2026-11-21.md), not a complete width/semantic specification or completion of the builds listed above.

    - [x] ~~Add the separate Windows 5.12 `wine-core` slice under Wine.~~ [32 measured cases](../protocol/probe-wine512-core-2026-11-21.md), not the full width table or completion of the builds listed above.
  - [x] ~~Relabel the 2.14–2.16 and Windows 6.00r2/r4/6.015 client-id rows in §2.4.~~ [Evidence limits](../protocol/client-id-inference-scope.md): outgoing sets stay inferred; receive-switch reads and captured token associations are separate claims. The remaining per-build measurements are listed in that note; other ledger rows remain open.

- [x] **Mac PowerPC start-up and input.** ~~Carry the one-shot engine timer, event registration and the input translator for 4.04r2, 4.20r6 and v5.~~ [Source](../client-internals/mac-ppc-startup-input-2026-11-09.md).
  - [ ] Read the v5 end consumers per event type, the key lookup table and the two post-window start-up helpers; then observe input delivery in a guest.

- [x] **Windows 4.20 render entry points and the 4.04r2 R01 run.** ~~Publish the render-seam check and the instrumented tutorial run.~~ [Render](../client-internals/windows-420-render-seams.md); [R01](../version-profiles/windows-404r2-teardown.md#instrumented-tutorial-run-r01); the core update rate and a rendered scene remain open (App. E#301, E#610).

- [x] **Publish the Android Classic static reading.** ~~Host, frame gate, collision, board, render, chat and the Classic 1.8 GS2 machine.~~ [Host and engine](../client-internals/android-classic.md); [GS2](../protocol/gs2-android-classic-18.md).
  - [x] ~~Decode the opaque Classic 1.8+ GANIs with a known-plaintext round trip.~~ [Resources](../client-internals/android-classic.md#resources): per-file DES, 47/47 round trip; decoder `tools/file-formats/classicgani.py`.
  - [x] ~~Bound Android login/token unreadness and chat/dispatch versus desktop 6.x from held notes.~~ [Login boundary](../client-internals/android-login-token-boundary.md); [protocol vs 6.x](../protocol/android-classic-protocol-vs-6x.md). Connect-routine token recovery and the inbound command map remain open.
  - [ ] Run the GS2 loop-budget and event-queue boundaries in an Android runtime.
  - [x] ~~Read how 2.2 loads its six double-encrypted GANIs.~~ Same 1.8 two-layer path; six are outer basename encrypt on the 1.8 ciphertext. [Resources](../client-internals/android-classic.md#resources).

- [x] **Record what the early Windows clients show when started.** ~~v0, v1 and v2 screenshot review.~~ [Source](../version-profiles/early-windows-screen-review-2026-11.md); scene and mechanic validation remain open (App. E#610).

- [x] **Qualify the supplied 701750 bridge and clock checkpoint.** [Note](../client-internals/v7-701750-bridge-clock.md) and manual §4.1.7 record the bounded static result. The ten retained function-validation records include the short getter; two managed-edge records are counted separately. Cadence, wrap/catch-up, collection/lifecycle semantics and older-build equivalence remain unresolved.

- [x] **Linux 3.04 local value-helper branches.** ~~Publish supported retained local conversion/assignment distinctions after overlap review.~~ [Source](../torque/304-npcs.md#retained-local-numeric-and-string-helper-branches) keeps type-specific behavior and general coercion unresolved.

- [x] **Exact Linux 3.04 show-image wrapper constants.** ~~Resolve the retained eight-wrapper mapping after document-only overlap review.~~ [Source](../torque/304-draw.md#exact-show-image-wrapper-constants-retained-static-review) separates internal constants/container behavior from known command presence and untested rendering.

- [x] **Linux 3.04 native-call evidence boundary.** ~~Review retained callback evidence without redoing native work.~~ [Qualification](../torque/linux-304-seven-operation-contract.md#native-call-evidence-beyond-the-seven-operations) separates static dispatch from unknown argument/results and registry policies.

- [x] **Qualify the imported Windows v4 alias.** ~~Corroborate retained carrier hash and PE resource fields.~~ [Source](../version-profiles/windows-v4-import-provenance.md); official package/release provenance remains unresolved.

- [x] **Correct exact build-614 encoder dispatch counts and selected arithmetic observations.** ~~Separate selector/target/default counts from emitted-property and name claims.~~ [Source](../protocol/v7-graal3d-player-properties.md#3-wire-codec-classic-plprop-still-in-v7-bin); exact IDs 15/16 conversion order/range and runtime remain unvalidated.

- [x] **Linux 6.01 x86 static program/state increment.** ~~Separate decoded preparation and selected saved-state behavior.~~ [Source](../client-internals/linux-601-x86-program-state.md); full handler recovery and lifecycle remain unresolved.

- [x] **Bound the exact Linux 6.03 local-file cache helper.** ~~Carry retained recognition, key/mode and stored-body/status distinctions.~~ [Source](../formats/linux-603-local-cache-helper.md); static-derived cases are not executed native results.

- [x] **Bound the Linux 6.x class-cache path.** ~~Carry the 197 metadata list, the zero-CRC path, the 161 request and the 6.01 x86 delivery split.~~ [Source](../formats/linux-6x-class-cache.md); fixtures, malformed files and execution remain untested.

- [x] **Document the v4 class-bytecode path (PLO 133).** ~~`PLI_UPDATECLASS` → raw 133 for 3.153–5.12 (including 4.20r8); CRC field vs weapons 193/158/132; not 197.~~ [Note](../protocol/class-bytecode-v4.md). A real 4.20r8 161→133 lab against seihai remains open.

- [x] **Document `NPCPROP_CLASS` vs v4 158 status (#55).** ~~CLASS+197 is GServer habit; 4.20r8 drops 197/140; CLASS/empty-line isolate open.~~ [Note](../npc-library/npcprop-class-v4-158-status.md).

- [x] **Document pre-3.0 gmap file re-send on every PLAYERWARP2.** ~~2.22 needs `.gmap` on disk when 49 arrives; once-per-session push fails when `saveimages` is off.~~ [Note](../protocol/gmap-file-on-warp.md). Real 2.22 wipe-maps / `saveimages=false` lab against the fixed servers remains open.

- [x] **Document per-version script packet guards (193/132/133 vs 197/140).** ~~Never classic bytecode ids to 5.24+/v6; never modern cache ids to pure 4.x; gate on profile `plo`.~~ [Note](../protocol/script-packet-guards.md). Transitional 5.00r7/5.12 preference lab remains open.

- [x] **Document PLO 181 peer-UDP opt-out.** ~~Layout, nearby-list reader, build range 2.17–5.24r4, preferred name `PLO_PLAYERNOUDP`.~~ [Note](../protocol/plo-181-player-noudp.md). Neighbouring-flag writers and non-lab send capture remain open.

- [x] **Document PLO 109 HTTP(S) download status.** ~~Layout `i5` + local name + URL; handled 5.24r4–6.03r7 (not 4.x / 5.12); Others Work “v6 only” softened; first-string scheme-check open.~~ [Note](../protocol/plo-109-httpdownload.md). Loopback store-as-A lab remains open.

- [x] **Publish the Windows 5.00r7 request and segment vectors.** ~~Carry the four authored vectors for the 158/161 requests, the mask-only container and the 4.04r2 `client.` flag.~~ [Source](../client-internals/windows-404r2-500r7-static-2026-11-09.md#four-authored-vectors-for-these-boundaries); none was captured or sent.

- [x] **Read the Mac OS X 6.11r1 GS2 runner.** ~~Carry selected handlers, the loop check, snapshot sleep/waitfor and calls.~~ [Source](../client-internals/mac-611r1-gs2-runner.md).
  - [ ] Authenticate the Mac 6.11r1 handler-table extent, read opcode 7 and the arithmetic/comparison handlers, and trace the snapshot queue's clock.

- [x] **Publish the later Linux 3.04 first-handler checkpoint.** ~~Carry same-object/thread and relocation-aware linkage.~~ [Source](../client-internals/linux-304-startup-reader.md#later-relocation-aware-first-handler-checkpoint); completion and original-client vector execution remain unproved.

- [x] **Identify the exact 2.05r2 `#6` association.** ~~Corroborate selected actor carried-NPC image and bounded producer/consumer paths.~~ [Checkpoint](../npc-library/gs1-message-codes-205r2.md#independent-carried-npc-association-checkpoint); full eligibility, selectors, receiver identity, lifetime and runtime remain open.

- [x] **Correct exact build-614 special-length arithmetic.** ~~Carry the retained static erratum.~~ [Note](../protocol/v7-graal3d-framing-and-packet-tables.md#classic-path-mode-0-bin); runtime and extreme-size handling remain unvalidated.

- [x] **Imported Linux provenance.** ~~Review imported documents and separate recovery leads from established behavior.~~ An owner-held note registers document hashes and limits.
  - [ ] Obtain full imported installer/executable identities and intact replacement archives before promoting reported 3.151/5.12 recovery failures into independently verified findings.

- [x] **Document shared Mac v5 animation-group lifecycle.** ~~Publish the bounded static result.~~ [Source](../client-internals/macos-v5-animation-group-lifecycle.md) retains native-runtime limits.
  - [ ] Obtain one naturally reached unchanged-client reader positive control; entry, consumed fields, successful return and rendering remain separate.
- [x] **Publish the rest of the Mac PowerPC broad static pass.** ~~Decompression workspace policy, the four gmap readers with 4.04r2 board dispatch, graphics context setup, transport, machine identity, event names, resource routing and the packaged-resource survey.~~ [Decompression](../protocol/macos-ppc-receive-decompression.md); [gmap readers](../formats/gmap-heights-mac-ppc.md); [runtime surfaces](../client-internals/mac-ppc-runtime-surface-2026-11-09.md).
  - [ ] Run an unchanged Mac client to the context helpers and record the real arguments. Record success and visible output separately.
  - [ ] Trace caller/state constraints for the assembly-confirmed `RANDOMSEEDS` boundary, and open the board helper that receives 12 or 13. [Assembly follow-up](../formats/gmap-heights-mac-ppc.md#randomseeds-assembly-follow-up).
  - [ ] Feed valid zlib members to an unchanged receiver near each build's capacity boundary, after a raw-frame positive control.
- [x] **Qualify Mac PowerPC receive stepping.** ~~Publish the bounded static result.~~ [Source](../protocol/macos-ppc-receive-framing.md) retains native-runtime limits.
  - [ ] Obtain one naturally reached unchanged-client reader positive control; entry, consumed fields, successful return and rendering remain separate.
- [x] **Linux 4.20 native-object bridge.** ~~Identify the selected concrete object-to-script registration boundary.~~ [Note](../client-internals/linux-420-native-object-bridge.md).
  - [ ] Observe the bridge initializer/callback and establish its ABI; static registration is not a live 3D session.
- [x] **Linux 3.04 selected Torque contract.** ~~Document the seven-operation static subset.~~ [Contract](../torque/linux-304-seven-operation-contract.md) preserves identity and runtime limits.
  - [ ] Validate independently authored Torque vectors on the exact original input; this note supplies no native execution results.
- [x] **Publish the Linux network/bootstrap evidence ledger.** ~~Convert the sanitized cohort summaries into a versioned coverage reference.~~ [Gate guide and data](../version-profiles/linux-network-bootstrap-evidence.md) preserve exact inputs, source lineage and distinct unknowns.
  - [ ] Extend measured gate coverage only with a qualified positive control and pinned new evidence; do not equate login, header recognition, parsing, execution and gameplay.
- [x] **Bound unpacked Windows 6.03 weapon-cache success.** ~~Publish the retained static increment.~~ [Source](../formats/windows-603-weapon-cache.md) preserves exact-input provenance and static-derived fixture status.
  - [ ] Validate a positive weapon-cache case and other callers in an identified runnable build; header recognition alone is insufficient.
- [x] **Bound installed Windows 5.00 event queue delivery.** ~~Publish the retained static increment.~~ [Source](../client-internals/windows-500-event-queue.md) preserves exact-input provenance and static-derived fixture status.
  - [ ] Validate named/enum gates, non-null argument stringification and runtime queue/service behavior in a positively controlled matching build.
- [x] **Bound Linux 3.04 GS1 source-weapon events and predicates.** ~~Carry the completed bounded research.~~ [Note](../npc-library/linux-304-gs1-runtime.md); remaining gates retain their own open scope.

- [x] **Record seven exact Linux client local-login baselines.** ~~Carry the completed bounded research.~~ [Note](../protocol/linux-local-login-matrix.md); remaining gates retain their own open scope.

- [x] **Observe Linux 6.03 network GS2 execution and continuation.** ~~Carry the completed bounded research.~~ [Note](../protocol/linux-603-network-gs2.md); remaining gates retain their own open scope.

- [x] **Plan further use of the retained platform research.** ~~Audit the publication baseline and assign next directions.~~ [Publication and experiment plan](research-data-publication-plan.md) separates completed intake, proposed derived references and assigned experiments.
  - [ ] Extend the [first public GS2 claim/evidence ledger and authored boundary vectors](gs2-claim-ledger.md) beyond its selected Linux 6.03r7 source set. Wider platform, lifecycle, original-executed fixture and publication criteria remain open; the derived slice is not a new native result.

- [x] **Link the exact 2.05r2 #p producer.** ~~Trace dispatch to its shared parameter list.~~ [Source](../npc-library/gs1-event-parameters-205r2.md) corrects callnpc delivery and retains queue/lifetime limits.
  - [ ] Extend event-parameter checks to nested contexts, scheduling, case/escaping, other event/source categories and builds; other E#203 field/format/render gaps remain.
- [x] **Resolve E#204 checked-build name-to-ID mapping.** ~~Replace documentation-order inference.~~ [Source](../npc-library/gs1-object-members-205r2.md) preserves first-match duplicate arrow dx and bounded getter semantics.
  - [ ] Extend the [selected numeric-member write paths](../npc-library/gs1-object-members-205r2.md#selected-numeric-member-write-path) to parser binding and other members; fallback/scanner behavior, enum meanings, specialized getters and other builds remain open.
- [x] **Catalog the exact 2.05r2 outer message selectors.** ~~Extract outer membership and bounded effects.~~ [Source](../npc-library/gs1-message-codes-205r2.md) separates catalog coverage from runtime/helper semantics.
  - [x] ~~Complete E#203 field identities (#6/#a/#L).~~ [Field identities](../npc-library/gs1-message-codes-205r2.md#field-identities-a-l-e-and-a-positive-carry-control): #a account name, #L recorded level name, positive #6 carry control.
  - [ ] Trace the #E writer and extend the [selected numeric wrapper](../npc-library/gs1-message-codes-205r2.md#selected-numeric-formatter-wrapper) into downstream formatting; quoted scanners and rendering remain open.
- [x] **Settle E#200 for the checked original 2.05 revision 2.** ~~Resolve the conflicting truth threshold.~~ [Source](../npc-library/gs1-condition-truth-205r2.md) separates zero/nonzero execution, name parsing and constant-comparison folding.
  - [x] ~~Extend condition checks to other builds.~~ [Per-build note](../npc-library/gs1-per-build-2026-11-13.md#conditions-bare-numbers-are-flag-names): bare numbers are false in 1.41r1 to 2.31; constant comparisons are 0 before 2.17.
  - [ ] Nonfinite/malformed values, aliases/precedence and named-flag collisions.

- [x] **Bound Linux 4.20r6 clock updates and advertised 3D-state predicate.** ~~Publish the completed sanitized scope.~~ [Source note](../client-internals/linux-420r6-clock-property.md) retains exact-build limits and remaining measurements.

- [x] **Bound Linux 4.20r6 container operands and post-load fusion.** ~~Publish the completed sanitized scope.~~ [Source note](../client-internals/linux-420r6-reader-fusion.md) retains exact-build limits and remaining measurements.

- [x] **Bound Linux 4.20r6 selector-11 saved-state and registration paths.** ~~Publish the completed sanitized scope.~~ [Source note](../client-internals/linux-420r6-selector11.md) retains exact-build limits and remaining measurements.

- [x] **Compare Linux receive cases and the 4.20r6 compiled-input chain.** ~~Publish the completed sanitized scope.~~ [Source note](../protocol/linux-cross-version-receive.md) retains exact-build limits and remaining measurements.

- [x] **Bound later Linux dispatch ranges and observed cached jumps.** ~~Publish the completed sanitized scope.~~ [Source note](../client-internals/linux-cross-version-dispatch.md) retains exact-build limits and remaining measurements.

- [x] **Compare bounded Linux embedded-script corpora across builds.** ~~Publish the completed sanitized scope.~~ [Source note](../client-internals/linux-cross-version-embedded-controls.md) retains exact-build limits and remaining measurements.

- [x] **Bound Linux packaged Torque streams and resource comparisons.** ~~Publish the completed sanitized scope.~~ [Source note](../formats/linux-torque-resource-scope.md) retains exact-build limits and remaining measurements.

- [x] **Bound Linux 3.04 startup and successful compiled-script reading.** ~~Publish the completed sanitized scope.~~ [Source note](../client-internals/linux-304-startup-reader.md) retains exact-build limits and remaining measurements.

- [x] **Correct the 4.04r2 script-extension absence claim.** ~~Recheck the defined-string export against retained code.~~ [Filter and native mission evidence](../torque/404r2-resource-filter.md) corrects the missing-literal inference; E#502–503 remain partially open for local-reader reachability.

- [x] **Narrow Appendix E#606 height-block placement.** ~~Test the exclusive claim that HEIGHTS belongs only in level files.~~ [Reader and fixture evidence](../formats/gmap-heights-404r2.md) supports named gmap blocks for Windows 4.04r2; rendering, server and packaging claims remain unmeasured.

- [x] **Compare macOS extracted resources.** ~~Extend the executable-only comparison with regular-file content and relative-name checks.~~ [Resource identity revision 1](../version-profiles/macos-resource-identity.md) records matching v3/v5 groups; historical attribution and original-container identity remain unverified.

- [x] **Link a recovered Linux 4.04r2 script to live loading.** ~~Carry the completed sanitized finding into reference documentation.~~ [Source note](../client-internals/linux-404r2-embedded-scripts.md) preserves the exact-build scope and remaining questions.

- [x] **Bound Linux 4.04r2 opcode dispatch and frame evidence.** ~~Carry the completed sanitized finding into reference documentation.~~ [Source note](../client-internals/linux-404r2-vm-dispatch.md) preserves the exact-build scope and remaining questions.

- [x] **Record Linux 4.04r2 sleep continuation preservation.** ~~Carry the completed sanitized finding into reference documentation.~~ [Source note](../client-internals/linux-404r2-sleep.md) preserves the exact-build scope and remaining questions.

- [x] **Record Linux 4.04r2 event ordering and deferred delivery.** ~~Carry the completed sanitized finding into reference documentation.~~ [Source note](../client-internals/linux-404r2-events.md) preserves the exact-build scope and remaining questions.

- [x] **Trace Linux 4.04r2 object-script delivery.** ~~Carry the static message-131 path and receive-switch scope into reference documentation.~~ [Source note](../protocol/linux-404r2-receive-scope.md) preserves network-fixture, lookup, callback and transport limits.

- [x] **Correct Linux 4.04r2 script API declaration ownership.** ~~Carry the completed sanitized finding into reference documentation.~~ [Source note](../client-internals/linux-404r2-api-ownership.md) preserves the exact-build scope and remaining questions.

- [x] **Publish the reviewed 4.04r2 carry-state relationships.** ~~Separate pickup transition, carried category and boolean carrying state.~~ [Static note](../client-internals/404r2-carry-state.md) and §4.5 carry the relationships; timing, keys, glove bounds and scene validation remain open in App. E#611.

- [x] **Carry bounded 4.04r2 initialization into the manual.** ~~Distinguish startup and instrumented offline state changes from gameplay.~~ [§4.8.5](../manual/04-behaviour/08-offline.md#485-windows-404r2-bounded-initialization-evidence) carries the observations; complete-scene validation remains open in App. E#610.

- [x] **Update the macOS preparation handoff.** ~~Record the later bounded PowerPC debugger checks and initial Lion boot test.~~ An owner-held follow-up preserves warnings and pending renderer/gameplay validation; Lion/v6 remains unvalidated.

- [x] **Carry macOS executable compatibility into the manual.** ~~Register the reviewed architecture and minimum-OS inventory as reference evidence.~~ [Compatibility note](../version-profiles/macos-client-compatibility.md) feeds §1.9; archive-label and resource equivalence remain open in App. E#609.

- [x] **Reconcile the 4.04r2 artifact-availability gap.** ~~Link the historical packer-stub note to the later recovered components.~~ [Recovery scope](../torque/v4-404r2-exe.md#later-recovery-does-not-change-this-exports-identity) closes availability only; static claim comparison and a complete 3D session remain open.

- [x] **Completed Linux teardown summary (2026-11-09).** ~~Collect Linux engine recovery in a dedicated retrieval folder.~~ [Linux handoff](../version-profiles/linux-teardown.md) indexes architecture findings, selected function recovery, complete scripting catalogs and bounded runtime evidence. Raw artifacts remain owner-held.

- [x] **Completed Windows teardown summary (2026-11-09).** ~~Refresh the owner-held collection after full component recovery and give Windows its own retrieval folder.~~ [Windows handoff](../version-profiles/windows-404r2-teardown.md) indexes the completed export, editable project, private package and original-carrier 3D provenance; raw material stays outside Git.

- [x] **Retire the public `workingpapers/` folder (2026-11-11).** ~~Move cited findings into topical notes and keep working papers private.~~ Findings moved to `version-profiles/`, `client-internals/` and `protocol/`; the evidence ID list moved to [docs/evidence-index.tsv](evidence-index.tsv); lab-status and handoff notes are owner-held.

- [x] **Platform workingpapers handoff (2026-11-08).** ~~Index the collected platform research and separate macOS teardown material.~~ Its curated findings now live in topical notes (see [Windows](../version-profiles/windows-404r2-teardown.md), [Linux](../version-profiles/linux-teardown.md) and [macOS compatibility](../version-profiles/macos-client-compatibility.md)), with evidence identities and explicit remaining runtime tests. Raw artifacts remain in owner-held project files.

- [x] **Bound arrays.dat membership claims.** ~~Check the disputed list membership and union counts.~~ [Static file note](../formats/arrays-membership-2026-11-09.md) preserves input identity and E#100/E#101/E#608 runtime questions.

- [x] **Correct E#201 stored signatures.** ~~Reconcile four literal GS1 letter sequences.~~ [Exact-input note](../npc-library/gs1-signatures-205-followup.md) corrects the table; runtime argument semantics remain open.

- [x] **Correct E#300 static timer presence.** ~~Reconcile the three missing survey timer cells.~~ [Exact-build note](../client-internals/early-form-timers-2026-11-09.md) records stored configuration; runtime timing remains open.
  - [x] ~~Show the callbacks execute.~~ [Callback execution](../client-internals/early-form-timers-2026-11-09.md#callback-execution): 61, 61 and 60 hits in 3 s.
  - [ ] Measure elapsed cadence without debugger overhead, and runtime timer/idle changes.

- [x] **Resolve E#7 receive-revision discrepancy.** ~~Check the disputed 47/168 revision boundaries.~~ [Exact-input note](../client-internals/receive-dispatch-revision-boundaries-2026-11-09.md) settles static route presence only.

- [x] **Locate the 1st Graal death-counter increment.** ~~Resolve the earlier limited-export gap.~~ [Static counter note](../client-internals/first-graal-death-counter-2026-11-09.md) establishes progression to 30 without a wall-clock duration.

- [x] **Recover the 1st Graal half of E#307.** ~~Read exact step, probe and nudge tables.~~ [Static geometry](../client-internals/first-graal-movement-2026-11-09.md) preserves 1.39 and runtime-state limits.

- [x] **Correct original 2.05r2 FILE framing.** ~~Separate receiver evidence from historical server branches.~~ [Exact-input note](../protocol/file-205r2-prefix-lf.md) keeps persistence and fixture residuals open; server patches remain deferred.

- [x] **Decode bounded E#206 movement options.** ~~Read the exact queued consumer.~~ [Static follow-up](../npc-library/gs1-move-205r2.md) keeps scheduling and collision residuals open.

- [x] **1. Repo rules and task list.** Add `AGENTS.md`, `.cursor/rules/graal-analysis.mdc`,
  and this file. Fix the README opening line to match its Boundary section
  ("no raw decompiles, code or binary addresses").
  *Done in #152.*

- [x] **2. Leak scrub.** One PR per kind: (a) #154 `.pyc`; (b) #153 `FUN_` names;
  (c) #156 IPs/LAN/personal machines; (d) #157 official hostnames; follow-up #158
  loopback dotted literals → plain words / `<loopback>`. Guest password untouched.
  *Done when* the four leak greps in `AGENTS.md` return nothing (third line: review
  hits by eye).

- [x] **3. CI for the checks.** `.github/workflows/checks.yml`: four AGENTS.md leak
  greps (fail on any hit; IP grep has no loopback whitelist), `pytest tools/lab-servers`,
  smoke `resolve.py` + synthetic GR-V1 `grv1-decoder`. Fail-demo branch
  `cursor/ci-leak-checks-fail-demo-b5fd` proved the IP step red.
  *Done in #159.*

- [x] **4. pyReborn study into the repo.** ~~Add as `client-internals/pyreborn-study/`
  with the MIT note; keep `file:line` citations; drop pasted pyReborn code.~~
  [Study](../client-internals/pyreborn-study/README.md), from the public MIT
  `hosler/pyreborn` and its siblings (#244).

- [x] **5. Graal3D collision as plain behaviour (unblocks `seihai-g3d` G3D-1).**
  Per-face step test in `graal3d/collision.md` with tags: radius 5, step height 30,
  slope (ny > 0 / attach > 0.2), wall distances 3 / −5, probe order. Static PE float
  read of `Graal3D.exe` (no decompile on Drive; no C committed). Wine lab still needs
  native `d3drm.dll` for live confirmation.
  *Done in #164.*

- [x] **6. Graal3D camera (unblocks G3D-2).** Follow distance 220, look height +80,
  turn ±5°/tick, pitch −0.15 rad, follow rule **[bin]** (`graal3d/camera.md`, #163).
  Field of view is the Direct3DRM initial field **0.5**: a square window from −0.5
  to 0.5 on the front plane at distance 1, opening `2×atan(0.5)` ≈ 53.13° on either
  axis. No field constant in the client PE **[bin]**; the value is the library
  default **[doc]** (SDK `SetField` / `SetFront` remarks, and Wine's native-matching
  `d3drm` viewport test). The degree figure is arithmetic on that plane **[inf]**.
  Live confirmation of the follow numbers still needs native `d3drm.dll`.
  ~~The far plane stays open.~~ Settled 2026-11-13: the February 2000 exe calls
  `SetBack(5000)` right after `CreateViewport` **[bin]** (`graal3d/camera.md`,
  App. E#500).
  *FOV pinned in `graal3d/camera.md`.*

- [x] **7. NPC-Control protocol note (unblocks `seihai-rc` stage 5).** Write
  `protocol/npc-control.md` from `tools/remotecontrol.md`, Squirrel's `npccontrol`
  material and a loopback NC run against the GServer-v2 lab.
  *Done in #155.*

- [x] **8. `#n` in `setcharprop` (server brief A3.6).** What original servers did with
  `#n` in a `setcharprop` value, from lab evidence (GServer13 1999 under Wine on
  loopback, and the 2.05 client). Add to `npc-library/gs1-reference-205.md` or a short
  `server-notes/` note.
  *Answer in `server-notes/setcharprop-hash-n.md` (#160): value `#n` → action player's
  nick **[srv]**; GServer13 has no `setcharprop` **[bin]**; live GServer-v2+2.05 lab
  still open.*

- [x] **9. Damage and file-transfer open points (loopback captures).** Partial close
  without new Wine (#165): strike + link for bomb/arrow/baddy powers
  (`damage-sources.md`), CURPOWER + respawn + default-weapon partial
  (`lab-captures-2026-10-25`), GWEBL001/`PLO_LEVELMODTIME`
  (`formats/gwebl001-cache.md`), save folders 1.39/2.00 + empty-stream guard (batch k),
  pre-2.1 settled-name no re-check (batch e `01-request-lists`). Static read of 2.05 rev 2
  and 2.22 (`decomp-findings-2026-10-25-e/04-name-index-case-link.md`): file-index order
  (newer file in 2.22, first hit in 2.05), plain A–Z case fold, and packet 40's link
  (a horse does not change it). ~~**Still open:** the rest of the 2.22 default file-check set.~~ Done with a server that answers: 13 checks (id 34) with a full folder, 17 (id 23) with only the start files, at most four per frame ([2026-11-19 run](../live-runs/open-issues-2026-11-19/README.md#4-245-222-login-default-checks-with-a-server-that-answers)). ~~**Still open:** maps folder
  in 2.1–2.16.~~ Done 2026-11-20: the `maps` save rule first appears in Graal 2002 ver9 (2.1.0.0, 30 Oct 2001); ver7 and ver8 lack it (`client-internals/graal2002-save-folders-2026-11-20.md`, manual §2.7.6). 2.12–2.16 have no binary (#439).
  Tracked in #245.

- [x] **10. Long handler layouts per build.** PLAYERPROPS (9), OTHERPLPROPS (8),
  NPCPROPS (3) and LEVELLINK (1) for 2.00, 2.04, 2.05 rev 2, 2.17.1, 2.22 and 2.31,
  plus UDP ids 0/15/22 for 2.00–2.04 and gen-3 insertion for 2.01–2.04.
  Tables: `version-profiles/plo-*-layouts.tsv`, `udp-ids-200-204.tsv`,
  `gen3-insertion-200-205.tsv`. Open questions 1, 3, 4 in batch-c `10-…` struck.
  *Done in #162.* (2.04 / 2.01–2.03 `.c` not on Drive; those rows are endpoint +
  batch-c bracketed.)

- [x] **11. 1998 to 1.41 rules (matrix unknown #1).** Death, hurt and knockback, sword
  reach and the wall test for 1.39 first, then 1.32 and ~~1st Graal~~. Decompiles plus Wine
  runs against GServer13 or the 1998 relay on loopback.
  *1.39 done in #161 / `version-profiles/matrix/rules-139.md`. 1st Graal done in
  `version-profiles/matrix/rules-1st-graal.md` (static read of the VCL-lossy export;
  the death-counter increment is not tagged). 1.32 done in
  `version-profiles/matrix/rules-132.md` (static read of a 1.32 export; respawn
  heart value not tagged).* Closes #246.

- [ ] **12. Keep Seihai's fixture reader working.** Any PR that edits
  `version-profiles/*.toml` or `client-internals/version-profiles/*.toml` runs Seihai's
  `tools/gen_profile_fixture.py` against the edited file. Do not commit the generated
  fixture to `seihai` from here.

- [x] **13. A capture of a real 5.x/6.x `Login` session** (matrix unknown #3). Done 2026-11-13
  against a community Login server with the Windows 6.03r7: `protocol/login-session-observed.md`.
  The official server's look (matrix unknown #3) is still open. History of this task:
  On hold. Do not connect. Tracked by GitHub issue #247. The decision stays open.
  `protocol/login-session-known.md` records what a Login server is already known to
  send and which steps are still unobserved. Resume only in this order, the same
  order as #247: (1) the owner comments yes or no on #247; (2) if yes, write the
  capture plan before any connection; (3) redact per `AGENTS.md` and write the note;
  (4) tick this task. Public servers stay off until that written yes is on the issue.
  - [x] Owner-supplied capture, 2026-11-07, port 14900, Windows 6.113.
    The clear hello is `GNP1905C`; the bytes after it are ciphertext, so the
    Login server's packet ids stay unobserved.
    `protocol/v6113-list-capture.md`. The parent item stays open.
  - [x] Full capture, 2026-11-07, 241 s, 46225 frames. UDP ports are
    inventoried in `protocol/v6113-udp.md`. The same clear hello is on
    TCP 14900 and TCP 14882. No UDP is on those remotes, and no UDP
    port is one above a TCP port. The bytes after the hello are still
    ciphertext. The parent item stays open.
  - [x] Full capture, 2026-11-07, 15236 frames. TCP 14900 is present.
    Three completed sessions start with `GNP1905C`; one SYN is unanswered.
    No UDP datagram to those remotes, and no UDP on 14900, 14901 or 14899.
    `protocol/v6113-udp.md`. The parent item stays open.
- [x] **14. Graal Technical Reference Manual: the 15-PR work plan.** Spec: issue #191.
  All fifteen PRs merged; `manual/` is on main with the checker, the carry check and
  the PDF build (Linux and Windows; macOS CI paused since 2026-11-08). TRM 0.0.3 (347 pages) and 0.0.4 (377 pages) are published; 0.0.5 (304 pages, sources footnoted, every table introduced, wide tables on landscape pages, an A3 system map with an A4 print copy and A3 insert) is built and waits for its tag.

- [ ] **15. TRM roadmap to 1.0.0.** The checklist is in issue #191 ("Roadmap to
  1.0.0"). 0.0.5 to 0.0.8 publish the research as it stands (owner, 2026-11-11,
  2026-11-19 and 2026-11-20; research paused after 0.0.8). Coverage, implementability, triage of the unknowns and release quality
  are the 1.0.0 criteria in #191, met in later releases; 1.0.0 sign-off is Squirrel's call. Research toward 1.0.0 is #370. Tick the items in #191 as PRs land.

- [ ] **16. Torque study and the 3.04 plan. Live work, top priority** (Squirrel,
  2026-11-13: there is no Torque hold; the 2026-11-05 "on hold" note was an agent error).
  The study and plan are merged (#242, stage checklist #250):
  `torque/study-torque-clients.md`, `torque/rebuild-plan-3.04.md`. Follow-ups wait in
  #243 (stage 0 reference captures of the real 3.04, the TGE 1.x licence check, Part X).
  The rebuild is graal-client-repro's (squirelworks/graal-client-repro#303).
  - [x] ~~Linux 3.04 stage-0 menu walk.~~ [Run](../live-runs/open-issues-2026-11-14/README.md#6-243-linux-304-stage-0-capture); manual §10.7.7. Log mode 6, one server-list tab, no in-game screen. The TGE 1.x licence check, the four-tab list and in-game screens stay open.
  - [x] v5 export, static read only (2026-11-07): `torque/launcher-5007.md`,
    `torque/engine-5007.md`, `torque/g3d-5007.md`, the 5.12 / 5.243 / 5.244 stubs,
    unpacked `torque/engine-530r3.md` and `torque/engine-531r4.md`.
  - [x] Component pass of the Linux 3.04 game units (the 2D session, drawing, NPCs and
    script, Graal TCP beside stock Torque, fmod): `torque/304-adventure.md`,
    `torque/304-draw.md`, `torque/304-npcs.md`, `torque/304-net.md`,
    `torque/304-audio-ui.md`.
  - [x] The two exe exports are one packer stub, and a later file-version 4.2.0.8 export includes the launcher, `GraalEngine.dll` and `Graal3DEngine.dll` (`torque/v4-404r2-exe.md`, `torque/v4-420r8-exe.md`, `torque/engine-4208.md`).
  - [x] Read the 3.04 Linux engine (2026-11-07): `torque/engine-304.md`.
    Stock TGE stays in the binary; Graal's game is `GuiGraalCtrl`.
  - [x] Unpacked Windows 6.00r2 and 6.00r4 (static read): no Torque 3D subsystem.
    `GuiGraal3DCtrl` is a GUI type beside `GuiGraalCtrl`. Torque field names and
    `GuiTilesCtrl` are absent from these two images.
    `client-internals/engine-600r2.md`, `client-internals/engine-600r4.md`.
   
  - [x] Read the skipped packed listings (2026-11-07). The two v4 exe
    listings are one Thinstall loader. Packed 5.12 still names its Delphi
    forms. `fmod.dll` is the UPX export list. Packed 6.037 and 6.113 export
    a `QPlay.exe` TLS surface and not Torque.
    `torque/skipped-v4-read.md`, `torque/skipped-v5-read.md`,
    `client-internals/skipped-v6-read.md`.
  - [x] Unpacked Windows 4.2.0.8, static read (2026-11-07). The launcher
    draws by host slots until a 3D start replaces them. `GraalEngine.dll`
    runs the session and has no `SimObject` console. `GameObject` in
    `Graal3DEngine.dll` is a `SceneObject`. `torque/4208-launcher.md`,
    `torque/4208-engine.md`, `torque/4208-g3d.md`.
  - [x] GS2 script machine in GraalEngine 4.2.0.8 and GraalEngine 5.0.0.7
    (2026-11-07), static read. `client-internals/gs2-vm-from-engines.md`. No Seihai crate was started.
  - [x] Cross-version Torque surface (2026-11-07): which modules are
    present, only a name, or absent from 3.04 through unpacked 6.00.
    `client-internals/torque-surface-by-era.md`.
  - [x] Read 5.0.0.7 for behaviour (2026-11-07): the launcher session,
    `TAdventure` and the script space, and the 3D mission, terrain and
    protocol-24 check. `torque/5007-launcher.md`, `torque/5007-engine.md`,
    `torque/5007-g3d.md`. The hold on writing the module stands.
  - [x] Unpacked Windows 6.1.1.3 against the 6.00 notes (2026-11-07).
    No `SimObject` console. `GuiTilesCtrl` is registered.
    `GuiGraal3DCtrl` is not a string; `GraalControl3D` is looked up
    beside `GUIContainer`. Five `new t2d` constructors are file text.
    `client-internals/unpacked-6113.md`.

- [x] **17. v6 own-engine reading.** The 6.x clients are Graal's engine. This pass
  is the June 2011 Windows exports and two packed exes. The packed shells stay
  unreadable, but unpacked images of both builds were read later on 2026-11-07
  (`client-internals/unpacked-6037.md`, `client-internals/unpacked-6113.md`), so
  a readable engine exists for both. Closed by those two notes.
  - [x] Unpacked 6.00r2 and 6.00r4 are `quattro_lib`: OpenGL drawing, a GS2
    shell, `TServer*` world objects and `TSocket`. Packed 6.037 and 6.113
    decompile as packer stubs. `client-internals/engine-600r2.md`,
    `engine-600r4.md`, `packed-6037.md`, `packed-6113.md`.
  - [x] The packed 6.037 and 6.113 listings were read past the stub
    (2026-11-07). The export directory is named `QPlay.exe` and lists
    CyaSSL, zlib and ciphers; the bytes at those exports are not the
    library, and the engine is still not in these two files.
    `client-internals/skipped-v6-read.md`. Item 17 stays open.
  - [x] The GS2 opcode switch in unpacked 6.00r2 and 6.00r4 (2026-11-07),
    same note as the 4.2 and 5.0 engines:
    `client-internals/gs2-vm-from-engines.md`. Item 17 stays open for the
    packed 6.037 and 6.113 executables. No Seihai crate was started.
  - [x] GS2 container, opcodes, and weapon/class load for 4.2.0.8,
    5.0.0.7, and unpacked 6.00r2 and 6.00r4.
    `protocol/gs2-client-vm.md`. Item 17 stays open.
  - [x] Effects of the GS2 opcodes the client VM accepts and the
    Preagonal compiler does not emit, including folds 200–242.
    `protocol/gs2-client-only-opcodes.md`. Item 17 stays open.
  - [x] Windows 6.1.1.3 re-read after the 2026-11-07 gap archive.
    The archive is the existing cleaned notes, not an unpacked image.
    The executable is still the `QPlay.exe` stub: one `KERNEL32` import,
    CyaSSL and zlib export names, no login, no GS2 switch, no Torque class.
    Neighbour diff against unpacked 6.00: `client-internals/engine-6113.md`,
    `protocol/v6113-wire.md`, `protocol/gs2-6113.md`. Issho is not
    implemented. Item 17 stays open.
  - [x] 6.1.1.3's engine is inside a Themida shell and is not in the
    Ghidra export. `client-internals/themida-pack.md`. Item 17 stays open.
  - [x] Read the 6.1.1.3 decompile itself (2026-11-07). The listing is
    106 functions. Three are the entry (clear a breakpoint byte, mix four
    kilobytes, breakpoint). The other 103 are export names whose bodies
    do not implement the CyaSSL or zlib calls, and the file has no GS2
    switch, GUI class or socket import.
    `client-internals/decompile-6113.md`. Item 17 stays open.
  - [x] Unpacked Windows 6.1.1.3 image read (2026-11-07). The upload is a
    Ghidra listing of the 8 August 2014 executable, not a raw exe. The
    `quattro_lib` engine is visible (about 9,300 functions). Packer
    section names and Oreans strings remain.
    `client-internals/unpacked-6113.md`. Item 17 stays open.
  - [x] Unpacked 6.1.1.3 wire and GS2 (2026-11-07). Generation-5 LCG,
    no compiled-in token, `0xFE` send slots, and the 6.00 GS2 switch
    (cases 54 and 121, folds 234–242, no 48 or 49).
    `protocol/unpacked-6113-wire.md`, `protocol/gs2-unpacked-6113.md`.
  - [x] Unpacked Windows 6.037 (static read, 2026-11-07). The listing
    is the `quattro_lib` engine: a code section, `TSocket`, and a GS2
    switch with cases 54, 121 and 200–242 and without 48 or 49.
    `GuiTilesCtrl` is constructed. `GuiGraal3DCtrl` is not a string.
    The packed 6.037 shell is unchanged. `client-internals/unpacked-6037.md`.
    Item 17 stays open.
  - [x] Static read for the 6.x repro checks (2026-11-07). The setprotocol
    header is filled `T`, then `I`, then `E`, then `L`. Ids 93 and 163 on
    the 6.1.1.3 generation-5 path send id 50 first. `onToall` takes a
    player and a text. The bind method's name was not found; the events
    are `onBind` and `onBindFailed`. `protocol/v6-repro-facts.md`.
    Item 17 stays open.
  - [x] Version resources on the skipped packer stubs (2026-11-07):
    `torque/skipped-version-stamps.md`. The two v4 exe uploads are one
    decompile, file version 4.0.4.2. The hold on writing the module stands.
    Manual §10.1.9.

- [x] **Document PLO 194 reset / CLEARWEAPONS status.** ~~Empty payload; per-generation clear amounts; separate 132 `login*` mark from unconfirmed 194 keep.~~ [Note](../protocol/plo-194-resetclient.md). Stock re-read + loopback for `login*`-keep remain open.

## Handoff (2026-11-07, historical)

The project moved to Cursor on 2026-11-07. Graal_analysis work there continues
from this list and #191 (TRM 0.0.5 is next). Start with graal-delphi's
`HANDOFF-CURSOR.md` (state of both repos, rules, on-hold work, open decisions),
then this file and `AGENTS.md`.
