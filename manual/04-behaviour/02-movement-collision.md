<!-- manual: kind=reference status=draft -->
# 4.2 Movement and collision

This chapter gives the walking step, the wall test, what blocks a point, the blocked-step counter and the actions that hang off it (push pose, ledge jump, pushing blocks and NPCs), grab and pull, water and lava, link following, and the gates that stop movement. Tile type values and the `arrays.dat` lists are defined in → §3.5; this chapter only says how movement uses them. Units are tiles and 50 ms ticks (→ §4.1.1). Facings are 0 up, 1 left, 2 down, 3 right.

> Status: draft. The rule is read in full for 2.05, 2.17.1, 2.22 and 2.31; the exact 1st Graal geometry is read statically, and the later published 1.39 numeric-table comparison is carried in §4.2.2.2. That comparison does not read the 1.39 branch code instruction by instruction; 3.x and 4.x are not in the notes. E#304 is settled in → §4.2.4; E#303, E#305, E#306 and E#307 are settled in → §4.2.3, §4.2.5, §4.2.8 and §4.2.2.2, E#308 in → §4.2.11 and E#309 in → §4.3.7.2.

## 4.2.1 The step

Walking is built from one step per key per tick. The rules below define that step: order, facing, vector and units [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#one-key-one-step).

| Rule | Detail | Source |
| --- | --- | --- |
| one key, one step | each arrow key held is one step per tick; with several held, the steps run in the order up, left, down, right, each from the position the previous one left; a diagonal is two steps | [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#one-key-one-step) |
| facing | the step first sets the player's facing to its direction | [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#one-key-one-step) |
| step vector | (0, -0.5), (-0.5, 0), (0, 0.5), (0.5, 0) by facing, times a speed factor | [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#one-key-one-step) |
| positions | doubles, in tiles | [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#one-key-one-step) |
| first tick | the first tick after the key goes down already moves the player | [live][2.05] (client-internals/player-mannerisms-live.md#walking-idle-and-running-in-place-live) |
| release | letting go switches to `idle` frame 0 in the next tick; there is no slow-down and no finishing step | [live][2.05] (client-internals/player-mannerisms-live.md#walking-idle-and-running-in-place-live) |
| walk animation | `walk` advances one frame per tick, 8 frames, 8-tick cycle | [live][2.05] (client-internals/player-mannerisms-live.md#summary-table-205-rev-2) |

### 4.2.1.1 Speed factors

The step vector is scaled by a speed factor. Each row gives one factor and the state that selects it [2.05] (client-internals/decomp-findings-2026-10-25-l/01-walking-body-box.md#step).

| Factor | When | Builds | Source |
| --- | --- | --- | --- |
| 1.0 | on foot, carrying or not (carrying does not slow the walk) | 2.05 | [2.05] (client-internals/decomp-findings-2026-10-25-l/01-walking-body-box.md#step); [live][2.05] (client-internals/player-mannerisms-live.md#lifting-carrying-hiding-and-throwing-live) |
| 1.2 | a high speed state | 2.05 | [2.05] (client-internals/decomp-findings-2026-10-25-l/01-walking-body-box.md#step) |
| 0.2 | hidden under a carried object: 0.1 tile per tick | 1.39, 1.41, 2.05, 2.22 | [live][1.39][1.41][2.05] (client-internals/player-mannerisms-live.md#cross-version-table); [1.39] (version-profiles/matrix/rules-139.md#wall--walk-test-bin-lab) |
| about 0.2 | hidden: 1.5 px per tick, steps of 2 and 1 px alternating | 5.x, 6.x | [wire] (protocol/v5v6-lab-play.md) |
| 0.4, 0.8 | 0.4 while the current gani matches the sleep slot, 0.8 riding (with duration adjustment; settled below) | 2.05 rev 2 | [bin][lab] (protocol/lab-appe-hostb-2026-11-20d.md#walking-speed-factor-04-on-205-e302); [lab] (protocol/lab-appe-hostb-2026-11-20c.md#walking-speed-on-205-e302) |
| swimming | the same 0.5 tile per tick as walking | 1.39, 1.41, 2.05, 2.22, 5.x, 6.x | [live] (client-internals/player-mannerisms-live.md#cross-version-table); [wire] (protocol/v5v6-lab-play.md) |

**Settled question, formerly E#302: Walking speed factors other than 1.0, 1.2 and the hidden 0.2.** Which states use the walking speed factors 0.4 and 0.8 was open. A read of the 2.05 walk and lab walks on 2.05 rev 2 settled it [lab] (protocol/lab-appe-hostb-2026-11-20c.md#walking-speed-on-205-e302); [bin][lab] (protocol/lab-appe-hostb-2026-11-20d.md#walking-speed-factor-04-on-205-e302).

| Part | Discussion | Source |
| --- | --- | --- |
| Settled | 2.05 picks the factor in this order: riding 0.8 (rising slightly the longer the ride), hidden 0.2, 0.4 while the current gani is the sleep gani (by name, or whatever `replaceani` put in the sleep slot), 1.2 for shield power 3 or more, else 1.0 | [bin] (protocol/lab-appe-hostb-2026-11-20d.md#walking-speed-factor-04-on-205-e302) |
| Settled | Measured: riding 0.8; `replaceani walk,sleep` 0.4; shield 3 gives 1.2; carrying any object kind, swamp, lava swamp, water, deep water and chairs all walk at 1.0 | [lab] (protocol/lab-appe-hostb-2026-11-20c.md#walking-speed-on-205-e302); [lab] (protocol/lab-appe-hostb-2026-11-20d.md#walking-speed-factor-04-on-205-e302) |
| Verdict | Verified on 2.05 rev 2. The best guess (0.8 a heavy carried object, 0.4 riding or the shield) is refuted. In ordinary play 0.4 is reached only through `replaceani` | [lab] (protocol/lab-appe-hostb-2026-11-20d.md#walking-speed-factor-04-on-205-e302) |

### 4.2.1.2 Walking speed by build

Walking speed was timed in live runs across the builds. Each row gives the step per tick and the resulting speed. The column stays the same from 1998 on [live] (version-profiles/matrix/live-runs-2026-10-30.md#walking-speed).

| Build | Step per tick | Speed | Source |
| --- | --- | --- | --- |
| 1st Graal | 0.5 | 10 tiles/s | [live] (version-profiles/matrix/live-runs-2026-10-30.md#walking-speed) |
| 1.0 (10th) | 0.5 | 10 tiles/s | [live] (version-profiles/matrix/live-runs-2026-10-30.md#walking-speed) |
| 1.1 (15th) | 0.5 | 10 tiles/s | [live] (version-profiles/matrix/live-runs-2026-10-30.md#walking-speed) |
| 1.32 | 0.5 | 10 tiles/s | [live] (version-profiles/matrix/live-runs-2026-10-30.md#walking-speed) |
| 1.39 | 0.5 | 10 tiles/s | [live][1.39] (client-internals/player-mannerisms-live.md#cross-version-table) |
| 1.41 rev1 | 0.5; a second copy of y moves in 0.25 steps (the view or the drawn position) | 10 tiles/s | [live] (version-profiles/matrix/live-runs-2026-10-30.md#walking-speed) |
| 2.00 | 0.5 | 10 tiles/s (9.3–10.0 measured, steps about 50 ms apart) | [live] (version-profiles/matrix/live-runs-2026-10-30.md#walking-speed) ; [lab] (client-internals/lab-cells-200-205-2026-11-13.md#200-walking-speed) |
| 2.05 rev2 | 0.5 | 10 tiles/s | [live] (version-profiles/matrix/live-runs-2026-10-30.md#walking-speed) |
| 2.17.1, 2.31 | 0.5 (read from the walking routine) | 10 tiles/s | [2.17.1][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md) |
| 2.22 | 0.5 (live and from the walking routine) | 10 tiles/s | [live][2.22] (live-runs/2gta-222-2026-10-30/README.md) |
| 1.3 test (GServer13) | 0.5 | 10 tiles/s | [live] (client-internals/live-gserver13.md) |
| 5.24r4, 5.30r3, 6.03r7 | 8 px (0.5) per tick | 10 tiles/s | [wire] (protocol/v5v6-lab-play.md) |

## 4.2.2 The wall test

### 4.2.2.1 Probe points (2.05 to 2.31)

Six points per facing, offsets from the sprite's top-left, read at the position the step would reach. They are numbered 0 to 5 in the order given:

| Facing | Fixed coordinate | The six points along the edge | Source |
| --- | --- | --- | --- |
| up | y + 1.0 | x + 0.525, 1.475, 1.525, 2.475, 2.525, 0.475 | [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#the-probe-points) |
| left | x + 0.5 | y + 1.025, 1.975, 2.025, 2.975, 3.025, 0.975 | [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#the-probe-points) |
| down | y + 3.0 | x + 0.525, 1.475, 1.525, 2.475, 2.525, 0.475 | [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#the-probe-points) |
| right | x + 2.5 | y + 1.025, 1.975, 2.025, 2.975, 3.025, 0.975 | [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#the-probe-points) |

Whether a step is allowed is decided by testing points on the player's body. The rules below give where those points lie, how a point maps to a tile, and what lies off the board [2.05] (client-internals/decomp-findings-2026-10-25-l/01-walking-body-box.md#six-probe-points-per-facing).

| Rule | Detail | Source |
| --- | --- | --- |
| body box | the points lie on the leading edge of a two-tile square, x + 0.5 to x + 2.5, y + 1 to y + 3 | [2.05] (client-internals/decomp-findings-2026-10-25-l/01-walking-body-box.md#six-probe-points-per-facing) |
| point to tile | `floor(v + 0.0001)`: a point on a tile line reads the tile that starts there; a value a hair under a whole number reads the tile above | [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#the-probe-points) |
| off the board | a tile outside 0 to 63 is the neighbour level's on a gmap, or a fixed tile outside a gmap | [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#the-probe-points) |
| off the board, default tileset | the wall test checks bounds first and calls off-board a wall; the type tests skip the bounds check and read id 632, which is in no list of the 2.22 `arrays.dat` | [2.05] (client-internals/decomp-findings-2026-10-28-b/01-tile-type-tests.md#the-default-tileset) |

### 4.2.2.2 The same test in earlier builds

Earlier builds were checked against the 2.05 test. Each row gives one build and how far its rule is known; several are live readings rather than reads of the code [bin] (client-internals/first-graal-movement-2026-11-09.md).

| Build | Rule | Source |
| --- | --- | --- |
| 1st Graal | exact-input static step/probe/nudge and stepped-axis snapping rules are in → §4.2.2.3; cadence and exceptional gates remain unmeasured | [bin] (client-internals/first-graal-movement-2026-11-09.md) |
| 1.1 (15th) | after bumping furniture x carried a 0.025 offset (26.925) while walking, which fits a nudge rule of the 2.05 kind; not read | [live][inf] (version-profiles/matrix/live-runs-2026-10-30.md#walking-speed) |
| 1.32 | six probe offsets per facing step from a per-facing table, separate probe routines on a horse; the numbers are unread; speed factors 1.0 normal, 0.2 hidden, 0.4 one carry pose, 1.2 a high item level, 0.8 and up on a horse; the measured 0.5 tile per tick makes the base step half a tile | [bin] (version-profiles/matrix/rules-132.md#wall-and-walk-test-bin); [live] (version-profiles/matrix/live-runs-2026-10-30.md#walking-speed) |
| 1.39 | six probe offsets per facing step: 1st Graal's inner points (x 0.6, 1.4, 1.6, 2.4; y 1.1, 1.9, 2.1, 2.9) on 2.05's edge lines (y 1.0 and 3.0, x 0.5 and 2.5), points 4 and 5 as in 2.05, and a ±0.125 nudge (→ §4.2.2.2) | [1.39] (version-profiles/matrix/rules-139.md#wall--walk-test-bin-lab); [bin] (client-internals/static-reads-appendix-e-2026-11-20-b.md#139-movement-tables-e307) |
| 1.39 | walking into a character NPC's side nudged the player along it at 0.125 tile per tick, and `playertouchsme` did not fire on that contact | [live][1.39] (client-internals/player-mannerisms-live.md#notes-per-build) |
| 2.05, 2.17.1, 2.22, 2.31 | as §4.2.2.1 to §4.2.4; the four agree on every table and constant | [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md) |

**Settled question, formerly E#307: probe, nudge and step tables of 1.39.** The numeric movement tables of 1.39 were open; a static read of its constant block settled them [bin] (client-internals/static-reads-appendix-e-2026-11-20-b.md#139-movement-tables-e307).

| Part | Discussion | Source |
| --- | --- | --- |
| Before | Six probes and the blocked-step counter shape were known without numbers; best guess the same tables as 2.05 | [1.39] (version-profiles/matrix/rules-139.md#wall--walk-test-bin-lab); [inf] (client-internals/first-graal-movement-2026-11-09.md#verification-and-limits) |
| Settled | 1.39 keeps 1st Graal's inner probe points (x 0.6, 1.4, 1.6, 2.4; y 1.1, 1.9, 2.1, 2.9) and its ±0.125 nudge, but uses 2.05's edge lines (y 1.0 and 3.0, x 0.5 and 2.5); points 4 and 5 (2.525, 0.475, 3.025, 0.975) and the half-tile step are the same in all three builds | [bin] (client-internals/static-reads-appendix-e-2026-11-20-b.md#139-movement-tables-e307) |
| Verdict | The guess was wrong: 1.39 is between 1st Graal and 2.05. 2.05 moves the inner points 0.075 outwards and makes the nudge 0.1. The 0.125 nudge agrees with the live 1.39 run | [bin] (client-internals/static-reads-appendix-e-2026-11-20-b.md#139-movement-tables-e307); [live][1.39] (client-internals/player-mannerisms-live.md#notes-per-build) |
| Left over | The 1.39 refusal and snap branches were not compared instruction by instruction | [inf] (client-internals/static-reads-appendix-e-2026-11-20-b.md#139-movement-tables-e307) |

### 4.2.2.3 Exact 1st Graal geometry

1st Graal's movement was read exactly from its executable. These rules give its coordinate system, camera and starting position. The input-scope row says which file they apply to [bin] (client-internals/first-graal-movement-2026-11-09.md#input-and-evidence-boundary).

| Rule | Detail | Source |
| --- | --- | --- |
| input scope | exact Windows x86 executable identified in the source note; no 1.39 or later-build equivalence is established | [bin] (client-internals/first-graal-movement-2026-11-09.md#input-and-evidence-boundary) |
| position | separate little-endian doubles for world X/Y; integer parts select cells of a 64×64 board, supporting tile units | [bin] (client-internals/first-graal-movement-2026-11-09.md#coordinates-and-candidate-step) |
| camera | ordinary 640-pixel-wide viewport: x + 1.5 − 20 horizontally, y + 2 − 14 vertically, clamped to the board; screen displacement is not world displacement | [bin] (client-internals/first-graal-movement-2026-11-09.md#coordinates-and-candidate-step) |
| initial position | new-game/restart stores (24.5, 30) via the coordinate setters; second local player adds 12 to X | [bin] (client-internals/first-graal-movement-2026-11-09.md#coordinates-and-candidate-step) |

Offsets below are ordered probes 0–5 from the candidate after adding the facing step; true means blocked [bin] (client-internals/first-graal-movement-2026-11-09.md#ordered-probes).

| Facing | Candidate delta | Ordered offsets | Source |
| --- | --- | --- | --- |
| up | (0, −0.5) | (0.6, 1.05), (1.4, 1.05), (1.6, 1.05), (2.4, 1.05), (2.525, 1.05), (0.475, 1.05) | [bin] (client-internals/first-graal-movement-2026-11-09.md#ordered-probes) |
| left | (−0.5, 0) | (0.55, 1.1), (0.55, 1.9), (0.55, 2.1), (0.55, 2.9), (0.55, 3.025), (0.55, 0.975) | [bin] (client-internals/first-graal-movement-2026-11-09.md#ordered-probes) |
| down | (0, +0.5) | (0.6, 2.95), (1.4, 2.95), (1.6, 2.95), (2.4, 2.95), (2.525, 2.95), (0.475, 2.95) | [bin] (client-internals/first-graal-movement-2026-11-09.md#ordered-probes) |
| right | (+0.5, 0) | (2.45, 1.1), (2.45, 1.9), (2.45, 2.1), (2.45, 2.9), (2.45, 3.025), (2.45, 0.975) | [bin] (client-internals/first-graal-movement-2026-11-09.md#ordered-probes) |

The second table gives what 1st Graal does when a step is blocked: the sideways nudge, its conditions, and the refusal [bin] (client-internals/first-graal-movement-2026-11-09.md#refusal-and-sideways-movement).

| Rule | Detail | Source |
| --- | --- | --- |
| nudge axis/size | up/down: ±0.125 X; left/right: ±0.125 Y | [bin] (client-internals/first-graal-movement-2026-11-09.md#refusal-and-sideways-movement) |
| positive nudge | probe 0 blocked and probes 2, 3, 4 clear | [bin] (client-internals/first-graal-movement-2026-11-09.md#refusal-and-sideways-movement) |
| negative nudge | otherwise, probes 0 and 1 clear, probe 3 blocked and probe 5 clear; no new six-probe collection follows either nudge | [bin] (client-internals/first-graal-movement-2026-11-09.md#refusal-and-sideways-movement) |
| refusal | any of probes 0–3 blocked selects pushing and undoes the original facing delta; sideways nudge remains and clears the push count, otherwise the count increments | [bin] (client-internals/first-graal-movement-2026-11-09.md#refusal-and-sideways-movement) |
| snapping convention | for nonnegative coordinates, trunc is truncation toward zero; the helpers explicitly select it; all snaps affect the stepped axis | [bin] (client-internals/first-graal-movement-2026-11-09.md#refusal-and-sideways-movement) |
| up/down snap | when Y has a positive fractional part: up sets Y to trunc(Y); down sets Y to trunc(Y + 1) | [bin] (client-internals/first-graal-movement-2026-11-09.md#refusal-and-sideways-movement) |
| left/right snap | when X + 0.5 has a positive fractional part: left sets X to trunc(X + 0.5) − 0.5; right sets X to trunc(X + 1.5) − 0.5 | [bin] (client-internals/first-graal-movement-2026-11-09.md#refusal-and-sideways-movement) |
| counters | count ≥ 38 becomes 18; at 18 a passing ledge predicate selects an eight-tick hop; the selected count-28 helper can suppress the caller's normal commits after making its own coordinate updates | [bin] (client-internals/first-graal-movement-2026-11-09.md#refusal-and-sideways-movement); [bin] (client-internals/first-graal-movement-2026-11-09.md#selected-count-28-grid-transition) |
| limits | static constants/branches only; no new runtime cadence, all-state-gate or complete object-list validation; the 1.39 tables are in → §4.2.2.2 | [bin] (client-internals/first-graal-movement-2026-11-09.md#verification-and-limits) |

The selected count-28 call requires the shown blocked-movement gate and a clear sideways-nudge flag. Its helper queries a sample point within 0–63 on each axis using a 64-column index and matches the sampled value to one position in a nested 2×2 pattern, without verifying the entire original region. After two point tests return false, the first nested 2×2 loop saves each old value at anchor `a` and immediately replaces that cell from the corresponding position at `a + 2d`; a second loop writes the saved values at `a + d`, where `d` is the up/left/down/right unit vector. The accessors read and write a 32-bit field of selected records, without identifying a storage class. It calls the selected rectangle-submission helper described below, updates both coordinates by `d` through the setters and returns 1; the caller then skips its normal setters. Suppressing those caller commits does not mean no movement. Pattern and storage-class identities, other callee effects, exceptional state gates and elapsed cadence remain open; G064 is partial. [bin] (client-internals/first-graal-movement-2026-11-09.md#selected-count-28-grid-transition)

The selected post-transition helper receives a four-by-four region before both coordinate setters. Nonnull fields on the receiver and main object gate its loops; grid values select source rectangles and destination grid coordinates are scaled by sixteen. For ordinary nonnegative grid value `t`, source origins are `((t mod 16) + 16*(t div 512))*16` and `((t div 16) mod 32)*16`, with sixteen added for opposite edges; signed correction paths preclude a full negative-domain claim. The downstream helper checks its source and a descriptor result before further dispatch. Related-object gates can recursively submit the same region; a separate path directly assigns the related grid-storage pointer rather than cloning it, without establishing that the transition calls that path. This is gated rectangle submission, not proven graphics API, visible redraw, recursion termination, object class, pointer lifetime, complete state or cadence. [bin] (client-internals/first-graal-movement-2026-11-09.md#selected-post-transition-rectangle-submission)



## 4.2.3 What blocks a point

Tested in this order; the first hit blocks:

| # | Test | Source |
| --- | --- | --- |
| 1 | a player-sized box list with two skip flags; the selected 2.05 rev 2 producer trace identifies level players, with online/level-condition and temporary movement-flag gates rather than a user option. Other-build producer identities and those gate bindings were not independently rechecked | box comparison: [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#the-probe-points); selected 2.05 rev 2 identity/gates: [bin] (client-internals/static-reads-appendix-e-2026-11-20-c.md#the-two-lists-in-the-205-blocked-point-test-e303) |
| 2 | the level's NPCs that have a blocking shape or image | [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#the-probe-points) |
| 3 | a 1.5 × 2 enabled box list; selected 2.05 rev 2 producer tracing identifies level bombs, covering x + 0.25 to x + 1.75, y to y + 2. Placing or putting down a carried bomb enables it; that producer identity was not independently rechecked in other builds | box comparison: [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#the-probe-points); selected 2.05 rev 2 identity/gates: [bin] (client-internals/static-reads-appendix-e-2026-11-20-c.md#the-two-lists-in-the-205-blocked-point-test-e303) |
| 4 | chests: each covers x to x + 2, y to y + 2, edges included, opened or not | [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#the-probe-points) |
| 5 | the tile, which blocks unless it is in the passable list or the liquid list of `arrays.dat` (arrays 0 and 1, → §3.5.3) | [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#the-probe-points) |

**Settled question, formerly E#303: two unidentified lists in the blocked-point test.** What fills the two object lists that the selected 2.05 rev 2 blocked-point test reads was open; a static read of what adds to each list settled that build-bound question [bin] (client-internals/static-reads-appendix-e-2026-11-20-c.md#the-two-lists-in-the-205-blocked-point-test-e303).

| Part | Discussion | Source |
| --- | --- | --- |
| Before | One list of player-sized boxes with two flags, read only with a "client option" on; one list of 1.5 × 2 boxes with an enabled flag. Best guess: other players, and NPCs or baddies | [bin] (client-internals/decomp-findings-2026-10-25-m/open-questions.tsv) |
| Settled | The 1.5 × 2 list is the level's bombs: only placing a bomb and putting down a carried bomb add to it, each setting the enabled flag. The player-sized list is the level's list of players. The "option" is a temporary flag that a few movement routines set around their own probes and the walking step clears, and the test also needs the client to be online | [bin] (client-internals/static-reads-appendix-e-2026-11-20-c.md#the-two-lists-in-the-205-blocked-point-test-e303) |
| Verdict | Half right: the first list is players, as guessed, but ordinary walking does not test it; the second is bombs, not NPCs or baddies | [bin] (client-internals/static-reads-appendix-e-2026-11-20-c.md#the-two-lists-in-the-205-blocked-point-test-e303) |
| Left over | Which movement routines set the players flag; whether 2.22 and 2.31 keep the same lists | [inf] (client-internals/static-reads-appendix-e-2026-11-20-c.md#the-two-lists-in-the-205-blocked-point-test-e303) |

### 4.2.3.1 How the tile is answered, by tileset

What counts as a wall depends on the tileset type. Each row gives one type and the rule that answers the wall test for it [2.05] (client-internals/decomp-findings-2026-10-28-b/01-tile-type-tests.md#the-default-tileset).

| Tileset type | Wall | Source |
| --- | --- | --- |
| 0 (default, `pics1.png`) | not in array 0 and not in array 1; looked up by binary search of each sorted list, with no 4096-entry table built | [2.05] (client-internals/decomp-findings-2026-10-28-b/01-tile-type-tests.md#the-default-tileset) |
| 1, 2 (new kind) | a fixed rule on the tile id: id 32; rows 26 and 27 with column 2 or more; rows 30 to 47, 84 to 95, 116 to 127; row 128 or more with `row / 16` odd (row = id / 16, column = id % 16) | [2.05] (client-internals/decomp-findings-2026-10-28-b/01-tile-type-tests.md#tilesets-of-the-new-kind) |
| 5 | no board rule; only NPC shapes have types | [2.05] (client-internals/decomp-findings-2026-10-28-b/01-tile-type-tests.md#which-rule-applies) |
| any | a `setshape2` NPC shape the player stands on answers first | [2.05] (client-internals/decomp-findings-2026-10-28-b/01-tile-type-tests.md#which-rule-applies) |

Consequences on the default tileset:

| Rule | Detail | Source |
| --- | --- | --- |
| lava is liquid | the liquid list holds lava too, so lava is walkable and the swim test is true on it | [2.05] (client-internals/decomp-findings-2026-10-28-b/01-tile-type-tests.md#the-default-tileset) |
| deep water | a tile in none of arrays 0 to 3 is a wall: the dark deep-water tile 3644 blocks, and `push` comes on the 18th refused step | [2.05] (client-internals/decomp-findings-2026-10-28-b/01-tile-type-tests.md#the-default-tileset); [live][2.05] (client-internals/live-trace-205.md#water-and-lava-live-new4nw) |
| shallow water | a tile only in the passable list is walked on, not swum in | [2.05] (client-internals/decomp-findings-2026-10-28-b/01-tile-type-tests.md#the-default-tileset) |
| several lists | a tile can be in several lists; in the 2.22 file 6 of the 133 throw-through tiles are passable, and the 9 lava tiles that are not liquid are all passable, so they are walked on and still burn | [file][2.05] (client-internals/decomp-findings-2026-10-28-b/01-tile-type-tests.md#the-default-tileset) |
| thrown objects | a thrown object stops on a tile that is not type 20 and that the wall test calls a wall | [2.05] (client-internals/decomp-findings-2026-10-28-b/01-tile-type-tests.md#the-default-tileset) |
| scripts | `onwall(x, y)` is this wall test; `onwater(x, y)` is the type 11 test, true on lava; on the classic board that test is the id range 64 ≤ id < 288, matching the type 11 step of the rule above [2.05][bin] (npc-library/gs1-move-205r2.md#options-and-collision); `tiletype(x, y)` returns -1 on the default tileset, 1 on type 5, and the fixed rule on types 1 and 2 (an NPC shape's type wins when above 1); 2.00 to 2.04 carry the same three names, their code not compared | [2.05] (client-internals/decomp-findings-2026-10-28-b/01-tile-type-tests.md#script-functions) |

## 4.2.4 Refused steps, nudges and snaps

When a step is refused the client does more than stop. The steps below are applied in order: a corner nudge, taking the step back, and a snap flush to the wall [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#decision).

| Step | Rule | Source |
| --- | --- | --- |
| decision | points 0 to 3 decide: all four free keeps the step, any blocked refuses it | [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#decision) |
| 1. corner nudge | if point 0 is blocked and points 2, 3 and 4 are free, add +0.1 across the edge (+x for up and down, +y for left and right); else if points 0 and 1 are free, point 3 is blocked and point 5 is free, add -0.1; the nudge is added to the stepped position | [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#on-a-refused-step) |
| 2. take the step back | subtract the step vector times the speed factor; the nudge stays | [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#on-a-refused-step) |
| 3. flush snap | along the facing only, when the coordinate has a fraction above 0: up `y = floor(y)`; left `x = floor(x + 0.5) - 0.5`; down `y = floor(y + 1)`; right `x = floor(x + 1.5) - 0.5`; there is no wall test on the snapped position | [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#on-a-refused-step) |
| parent | on a platform object or with a parent, the snaps are relative to the parent's position | [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#on-a-refused-step) |
| after every step | accepted or refused, `y` snaps to `floor(y + 0.0625)` if its fraction is under 0.0625 or over 0.9375, and x the same on `x + 0.5` (`x = floor(x + 0.5 + 0.0625) - 0.5`); then the position is stored, so a refused step still moves the player by the nudge and the snaps | [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#after-every-step) |
| state | a refused step puts the player in the pushing mode (mode 1) | [2.05] (client-internals/decomp-findings-2026-10-25-l/01-walking-body-box.md#rule); [2.05] (client-internals/ledges-push-pull.md#player-modes-involved) |

Consequences of the rule:

| Rule | Detail | Source |
| --- | --- | --- |
| left and up | the probe is inside the body box, so the body stops with its edge on the wall's tile line without a snap | [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#what-this-means-for-stopping-positions) |
| right and down | the probe is the tile line one tile beyond the body; the step that would put the body's edge on a wall's line is refused, and the flush snap moves the body that half-tile | [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#what-this-means-for-stopping-positions) |
| gaps | a two-wide body fits a two-tile gap and not a one-tile gap | [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#what-this-means-for-stopping-positions) |
| corners | pressing against the end of a wall slides the body round it at 0.1 tile per tick, ten ticks per tile | [2.05][2.22][2.31] (client-internals/decomp-findings-2026-10-25-m/01-walking-rule.md#what-this-means-for-stopping-positions) |
| sliding along a wall | holding Down into a wall and adding Right walks right at full speed with `walk`; the push pose ends in that tick | [live][2.05] (client-internals/player-mannerisms-live.md#walking-idle-and-running-in-place-live) |
| live confirmation | the stopping positions were walked on a live 2.22 and match the read (settled below) | [lab] (protocol/lab-appe-hosta-2026-11-20.md#walking-into-a-wall-on-222-e304) |

**Settled question, formerly E#304: Stopping positions and wire rounding.** Where a player stops after a blocked step, and how a position off the half tile is rounded on the wire, were open. Two labs and a read of the props writer settled them [bin][lab] (client-internals/static-reads-appendix-e-2026-11-20-hostb-final.md#wire-rounding-of-a-position-off-the-half-tile-222-e304).

| Part | Discussion | Source |
| --- | --- | --- |
| Stopping | On 2.22 a player walking into a wall stops flush at it (y 25.0, wire 50) from either half-tile alignment, then the push gani starts; against a 2 × 2 rock it stops flush at y 21.0, and with 0.5 or 1.0 tiles of overlap it slides off the corner through half-tile x values | [lab] (protocol/lab-appe-hosta-2026-11-20.md#walking-into-a-wall-on-222-e304); [lab] (protocol/lab-appe-hostb-2026-11-20c.md#walking-into-a-rock-on-222-e304) |
| Settled | Props 15 and 16 are written as `nearest(2x + 0.0001) + 32`: the nearest half tile, ties up, not truncation. 2.05 rev 2 writes the same byte as `floor(2x + 0.5 + 0.0001)` | [bin][lab] (client-internals/static-reads-appendix-e-2026-11-20-hostb-final.md#wire-rounding-of-a-position-off-the-half-tile-222-e304) |
| Lab | Ten scripted positions on 2.22 (for example 30.25 → 30.5, 30.24 → 30.0, 0.25 → 0.5, 30.75 → 31.0) all fit that rule; a prop is sent only when its rounded byte changes | [bin][lab] (client-internals/static-reads-appendix-e-2026-11-20-hostb-final.md#wire-rounding-of-a-position-off-the-half-tile-222-e304) |
| Verdict | The best guess (truncation) is refuted; stopping is flush as read | [bin][lab] (client-internals/static-reads-appendix-e-2026-11-20-hostb-final.md#wire-rounding-of-a-position-off-the-half-tile-222-e304) |

## 4.2.5 The blocked-step counter and the push pose

Refused steps are counted, and the count drives the push pose, ledge jumps and pushing. The rules below give how the count rises and resets and when the pose changes [2.05] (client-internals/ledges-push-pull.md#the-ledge-test).

| Rule | Detail | Source |
| --- | --- | --- |
| counting | a step counts when it is refused and no corner nudge was applied; a free step or a nudge sets the count to 0, and so does the first refused step after a free one | [2.05] (client-internals/ledges-push-pull.md#the-ledge-test) |
| shared counter | the blocked-step count and the grab's pull cycle share one per-player counter | [2.05] (client-internals/ledges-push-pull.md#player-modes-involved) |
| running in place | a refused step still advances the walk frame; the gani stays `walk` until the push pose or a jump takes over | [live][2.05] (client-internals/live-trace-205.md#ledge-jump-and-running-in-place-live-new3nw) |
| push pose | `push` replaces `walk` on the 18th blocked tick (0.9 s); at 38 the count goes back to 18 and the gani restarts at frame 0 | [live][2.05] (client-internals/player-mannerisms-live.md#walking-idle-and-running-in-place-live) |
| push frames | 5 frames × 4 ticks = the 20-tick wrap, so the pose loops seamlessly | [live][2.05] (client-internals/player-mannerisms-live.md#walking-idle-and-running-in-place-live) |
| sliding resets | after a slide the count goes on from 1, so the full 18 ticks pass again before `push`; pressing into the wall again after letting go starts at 1 | [live][2.05] (client-internals/player-mannerisms-live.md#walking-idle-and-running-in-place-live) |
| on the wire | `push` is sprite steps 14 + frame (SPRITE 11, 12, 13, 11, 12) | [2.05] (client-internals/ledges-push-pull.md#sprites-on-the-wire) |

By build:

| Build | Push at | Wrap | Push frame length | Source |
| --- | --- | --- | --- | --- |
| 1st Graal | count 18 (the ledge test); push frames while the count is above 17 and not carrying | above 37 back to 18 | unmeasured | [bin] (version-profiles/matrix/rules-1st-graal.md#wall-and-walk-test-bin) |
| 1.32 | 18 (hop: hop mode, counter 8, `jump.wav`) | above 37 back to **28**, so a long push cycles the last three push frames; pose 14 + (counter − 18) / 4 | unmeasured | [bin] (version-profiles/matrix/rules-132.md#wall-and-walk-test-bin) |
| 1.39 | 18 | 38 to 18 | about 2 ticks (video) | [live][1.39] (client-internals/player-mannerisms-live.md#cross-version-table); [1.39] (version-profiles/matrix/rules-139.md#wall--walk-test-bin-lab) |
| 1.41 | 18 | 38 to 18 | 4 ticks (`push.gani`) | [live][1.41] (client-internals/player-mannerisms-live.md#cross-version-table) |
| 2.05 rev 2 | 18 | 38 to 18 | 4 ticks | [live][2.05] (client-internals/player-mannerisms-live.md#cross-version-table) |
| 2.22 | the tick after 18 blocked ticks | 38 back to 18 | 5 × 4 ticks, looping; the 0 to 3 field of the memory trace is the tick count within the frame (see the settled question below) | [live][2.22] (client-internals/player-mannerisms-live.md#cross-version-table); [bin] (client-internals/static-reads-appendix-e-2026-11-20-g.md#the-222-gani-frame-fields-e305) |
| 5.24r4, 5.30r3, 6.03r7 | 0.85 to 0.90 s after the walk started | unmeasured | unmeasured | [wire] (protocol/v5v6-lab-play.md) |

**Settled question, formerly E#305: The 2.22 push frame field.** A memory trace of 2.22 showed a "push frame" field that cycled 0 to 3 every tick. That seemed to disagree with the 4-tick push frames measured live. A read of the 2.22 gani code settled it [bin] (client-internals/static-reads-appendix-e-2026-11-20-g.md#the-222-gani-frame-fields-e305).

| Part | Discussion | Source |
| --- | --- | --- |
| Settled | The player keeps its gani, a frame index and a tick count within the frame. Each tick the count goes up by 1; when it reaches the frame's length the frame index goes up by 1 and the count goes back to 0. Setting a new gani resets both; setting the same gani again changes nothing | [bin] (client-internals/static-reads-appendix-e-2026-11-20-g.md#the-222-gani-frame-fields-e305) |
| Settled | The traced "walk frame" field is the frame index; the traced "push frame" field is the tick count within the frame, so its 0 to 3 cycle shows 4-tick push frames (the stock `push.gani`, five frames of `WAIT 3`) | [bin] (client-internals/static-reads-appendix-e-2026-11-20-g.md#the-222-gani-frame-fields-e305) |
| Settled | While walking, the counter is set back to 18 once it reaches 38, and `push` is set each tick with the counter at 18 or more; five 4-tick frames match the 20-tick cycle | [bin] (client-internals/static-reads-appendix-e-2026-11-20-g.md#the-push-threshold-in-the-same-routine) |
| Verdict | Verified by read on 2.22; the best guess (another per-tick counter, Claim A stands) holds | [bin] (client-internals/static-reads-appendix-e-2026-11-20-g.md#the-222-gani-frame-fields-e305) |
| Left over | None for the push timing | [inf] (client-internals/static-reads-appendix-e-2026-11-20-g.md#not-covered) |

## 4.2.6 Ledge jumps

At certain counts the client checks for a ledge to jump down. The rules below give when that check runs, where it looks and where the player lands [2.05] (client-internals/ledges-push-pull.md#the-ledge-test).

| Rule | Detail | Source |
| --- | --- | --- |
| when | the ledge test runs at blocked count 18, and again every 20 steps (the wrap) | [2.05] (client-internals/ledges-push-pull.md#the-ledge-test) |
| test point | from the player's position by facing up, left, down, right: (1.5, 0.5), (0, 2), (1.5, 3.5), (3, 2) | [2.05] (client-internals/ledges-push-pull.md#the-ledge-test) |
| ledge tile | the tile there must be a ledge tile for that facing: array 8 of `arrays.dat` on the default tileset (→ §3.5.3), or rows 30 and 31, columns 8 to 15, on a tileset of type 1 or 2 | [2.05] (client-internals/ledges-push-pull.md#arraysdat) |
| landing | from (x + 1.5, y + 2): (0, -5), (-6.5, 3), (0, 7), (6.5, 3); the landing point must pass the walking test (not a wall, not a chest), or the player just keeps pushing | [2.05] (client-internals/ledges-push-pull.md#the-ledge-test) |
| sound | `jump.wav` at (x + 1.5, y + 2) when the jump starts | [2.05] (client-internals/ledges-push-pull.md#the-ledge-test) |
| flight | 8 ticks from the position after the refused step, the first in the same tick as the start; keys are not read until landing; the blocked-step counter counts down 7 to 0 as the jump timer | [2.05] (client-internals/ledges-push-pull.md#the-ledge-test); [live][2.05] (client-internals/live-trace-205.md#ledge-jump-and-running-in-place-live-new3nw) |
| gani | none of its own: the walk (or push) gani stays; no sprite of its own on the wire | [live][2.05] (client-internals/live-trace-205.md#ledge-jump-and-running-in-place-live-new3nw); [2.05] (client-internals/ledges-push-pull.md#sprites-on-the-wire) |
| mode | mode 2 for the 8 ticks | [2.05] (client-internals/ledges-push-pull.md#player-modes-involved) |

The flight, per tick `i` = 0 to 7:

| Facing | Position | Source |
| --- | --- | --- |
| up | `y0 - [1.5, 2.7, 3.8, 4.5, 5.0, 5.2, 5.2, 5.0][i]`; live from y0 = 14: 12.5, 11.3, 10.2, 9.5, 9.0, 8.8, 8.8, 9.0 | [2.05] (client-internals/ledges-push-pull.md#the-ledge-test); [live][2.05] (client-internals/live-trace-205.md#ledge-jump-and-running-in-place-live-new3nw) |
| down | `y0 + [-0.2, 0.2, 0.5, 1.5, 2.8, 4.0, 5.4, 7.0][i]` | [2.05] (client-internals/ledges-push-pull.md#the-ledge-test) |
| left, right | `x0 -/+ [1, 2, 3, 3.8, 4.5, 5.2, 5.8, 6.5][i]`, `y0 + [-0.2, -0.5, 0, 0.5, 1.1, 1.7, 2.3, 3.0][i]` | [2.05] (client-internals/ledges-push-pull.md#the-ledge-test) |

Two builds were compared with that rule. Each row gives what differs from 2.05 [bin] (version-profiles/matrix/rules-1st-graal.md#wall-and-walk-test-bin).

| Build | Difference | Source |
| --- | --- | --- |
| 1st Graal | at count 18 a passing ledge test sets the hop mode and the counter to 8; the hop follows a facing table for 8 ticks | [bin] (version-profiles/matrix/rules-1st-graal.md#wall-and-walk-test-bin) |
| 2.22, 2.31 | the same counts, probe points, flight curve and tables as 2.05; `jump.wav` plays only while the current gani is a built-in name (→ §4.2.12) | [2.22][2.31] (client-internals/ledges-push-pull.md#222-and-231) |

## 4.2.7 Pushing blocks and NPCs

Pushing a block is tried at a later count than the ledge test. The rules below give when it is tried, which tile counts as a block, and where the block may move [2.05] (client-internals/ledges-push-pull.md#pushing).

| Rule | Detail | Source |
| --- | --- | --- |
| when | at count 28 (checked before the step is counted, so on the 29th blocked step), and every 20 after | [2.05] (client-internals/ledges-push-pull.md#pushing) |
| trigger | the try first fires the trigger action `pushed` at the ledge test point, with the facing as its parameter (→ §4.2.9) | [2.05] (client-internals/ledges-push-pull.md#pushing) |
| block | the tile under that point is compared with the four tiles of the pushable block (array 16, entry 0, → §3.5.3); only that one tile is compared, and its place in the block gives the block's top-left | [2.05] (client-internals/ledges-push-pull.md#pushing) |
| target cells | from the block's top-left: up (0, -1) (1, -1); left (-1, 0) (-1, 1); down (0, 2) (1, 2); right (2, 0) (2, 1); none may be a wall, a chest, water, a chair or the lower half of a bed | [2.05] (client-internals/ledges-push-pull.md#pushing) |
| move | each old cell first takes the tile two cells ahead, then the block is written one cell ahead, so the row the block leaves gets the floor that was in front of it | [2.05] (client-internals/ledges-push-pull.md#pushing) |
| after | online, the 4 × 4 area round the old spot goes to the server as a board modify; the player moves one tile in the facing; `stonemove.wav` plays | [2.05] (client-internals/ledges-push-pull.md#pushing) |

### 4.2.7.1 Pushed NPCs

When there is no block, the push may move an NPC instead. The rules below give how the NPC is found, the permission it needs and how its path is checked [2.05] (client-internals/ledges-push-pull.md#pushed-and-pulled-npcs).

| Rule | Detail | Source |
| --- | --- | --- |
| lookup | with no block found, the level's NPC hit test at the point: a character NPC in x + 0.5 to x + 2.5, y + 1 to y + 3; a `setshape2` NPC by its shape's tile types; a gani NPC by its animation; any other by its image box `[x, x + w/16) × [y, y + h/16)`, where a transparent pixel is a miss for plain image NPCs | [2.05] (client-internals/ledges-push-pull.md#pushed-and-pulled-npcs) |
| permission | the NPC needs `canbepushed` (GS1 command 44, cleared by 45, → §8.2) | [2.05] (client-internals/ledges-push-pull.md#pushed-and-pulled-npcs) |
| edge test | with the NPC left out of its own test, every point along the edge it moves into is checked, one per tile, `t` while `t < x + w` (or `y + h`): up (t, y - 1), left (x - 1, t), down (t, y + h), right (x + w, t); sizes in pixels / 16, character and gani NPCs count as 48 × 48 | [2.05] (client-internals/ledges-push-pull.md#pushed-and-pulled-npcs) |
| blocked-point test for NPCs | other players (online only), blocking NPCs, two level object lists, and wall tiles; water does not stop an NPC | [2.05] (client-internals/ledges-push-pull.md#pushed-and-pulled-npcs) |
| move | the NPC moves one tile, the player one tile the same way, `waspushed` fires on the NPC (`actionpushed` has already fired), and the block sound plays | [2.05] (client-internals/ledges-push-pull.md#pushed-and-pulled-npcs) |
| water | a character NPC that crosses a water edge gets the splash and switches between `swim` and `idle` | [2.05] (client-internals/ledges-push-pull.md#pushed-and-pulled-npcs) |
| server | nothing is sent for the NPC move; the `pushed` trigger action is the only message | [2.05] (client-internals/ledges-push-pull.md#pushed-and-pulled-npcs) |
| 2.22 | the NPC lookup also searches the neighbouring map parts on a gmap | [2.22] (client-internals/ledges-push-pull.md#pushed-and-pulled-npcs) |

## 4.2.8 Grab and pull

Grabbing and pulling use the A key. The rules below give what A does first, what can be grabbed and how holding and pulling work [2.05] (client-internals/ledges-push-pull.md#grabbing-and-pulling).

| Rule | Detail | Source |
| --- | --- | --- |
| A key order | throw what is carried; else lift (→ §4.5); else grab | [2.05] (client-internals/ledges-push-pull.md#grabbing-and-pulling) |
| grab test | by facing (1.5, 0.9), (0, 2), (1.5, 3.1), (3, 2): a wall tile, or an NPC that blocks; nothing is grabbed when another player stands there | [2.05] (client-internals/ledges-push-pull.md#grabbing-and-pulling) |
| grab on NPCs | 2.05 grabs a blocking NPC only when a per-NPC flag (most likely the character-shape flag) is clear; 2.22 and 2.31 grab any blocking NPC, and search the neighbouring map parts | [2.05][2.22][2.31][inf] (client-internals/ledges-push-pull.md#222-and-231) |
| holding | the grab lasts while A is held; arrows do not move or turn the player; mode 5 | [2.05] (client-internals/ledges-push-pull.md#grabbing-and-pulling) |
| pull cycle | the arrow away from the wall sets the counter to 2 and starts `pull`; the counter runs 2 to 19 and back to 2 (18 ticks); a pull is tried whenever the arrow is held at 19; letting go of any arrow sets the counter to 1 | [2.05] (client-internals/ledges-push-pull.md#grabbing-and-pulling) |
| pull try | fires `pulled` one tile out from the body, (1.5, 0), (-0.5, 2), (1.5, 4), (3.5, 2) by facing, with the opposite facing as parameter, then reads the tile at the grab point | [2.05] (client-internals/ledges-push-pull.md#grabbing-and-pulling) |
| pullable block | array 16, entry 1 (→ §3.5.3); the two cells behind the player must be free, from the block's top-left: up (0, 4) (1, 4); left (4, 0) (4, 1); down (0, -3) (1, -3); right (-3, 0) (-3, 1); the block moves one tile towards the player (each old cell first takes the tile two cells behind), the player steps back one tile, and `lift.wav` plays, or `lift2.wav` when a byte of the pulled object is zero (→ §4.2.8) | [2.05] (client-internals/ledges-push-pull.md#grabbing-and-pulling); [bin] (client-internals/static-reads-appendix-e-2026-11-19.md#pull-sound-e306-205) |
| pulled NPCs | with no pullable block, an NPC with `canbepulled` (command 46, cleared by 47) is pulled: the two cells behind the player must be free from the whole-tile grab cell (up (0, 3) (1, 3); left (3, 0) (3, 1); down (0, -3) (1, -3); right (-3, 0) (-3, 1)), then the edge facing the player is checked (up (t, y + h), left (x + w, t), down (t, y - 1), right (x - 1, t)); NPC and player move one tile back and `waspulled` fires; nothing goes to the server | [2.05] (client-internals/ledges-push-pull.md#grabbing-and-pulling) |
| futile pull | on anything else (a wall, a rock too heavy for the glove, a push block) nothing moves; `pulled` still fires every 18 ticks and `pull` keeps playing | [2.05] (client-internals/ledges-push-pull.md#grabbing-and-pulling) |
| on the wire | `grab` is sprite step 19 (SPRITE 14); `pull` steps 20 + frame (SPRITE 15, 16, 17) | [2.05] (client-internals/ledges-push-pull.md#sprites-on-the-wire) |

**Settled question, formerly E#306: What picks `lift2.wav` for a pull.** Which flag makes a successful pull play `lift2.wav` instead of `lift.wav` was open; a static read of 2.05 settled it [bin] (client-internals/static-reads-appendix-e-2026-11-19.md#pull-sound-e306-205).

| Part | Discussion | Source |
| --- | --- | --- |
| Before | A player flag that was not traced; best guess a heavy-object flag | [2.05] (client-internals/ledges-push-pull.md#grabbing-and-pulling) |
| Settled | The choice reads a byte of the object being lifted or pulled, not a player flag: non-zero plays `lift.wav`, zero plays `lift2.wav` | [bin] (client-internals/static-reads-appendix-e-2026-11-19.md#pull-sound-e306-205) |
| Verdict | Verified by static read; the earlier note named the wrong owner of the flag | [bin] (client-internals/static-reads-appendix-e-2026-11-19.md#pull-sound-e306-205) |
| Left over | What the byte means for each object kind | [bin] (client-internals/static-reads-appendix-e-2026-11-19.md#pull-sound-e306-205) |

Pose timing by build:

| Build | Pull frames | Arrow released during a pull | A released after a pull | Source |
| --- | --- | --- | --- | --- |
| 1.41 | `grab` 1 frame (step 14), then `pull` 3 frames (steps 15–17, repeating); ticks per frame unmeasured | back to `grab` | `grab` stays until the next action | [live][1.41] (client-internals/player-mannerisms-live.md#cross-version-table); [lab][1.41r1] (live-runs/client-harness-2026-11-13/README.md#findings) |
| 2.05 rev 2 | 3 frames × 2 ticks | counter to 1; the pose stays `pull`, animating | `pull` loops until the next key moves the player | [live][2.05] (client-internals/player-mannerisms-live.md#grab-and-pull-live) |
| 2.22 | 3 × 2 (`pull.gani`) | stays `pull`, looping | as 2.05 | [live][2.22] (client-internals/player-mannerisms-live.md#cross-version-table) |
| 5.x, 6.x | unmeasured | unmeasured | unmeasured; `grab` and `pull` start in the next tick, the stone stays put, dust is drawn at the feet | [wire][shot] (protocol/v5v6-lab-play.md) |

## 4.2.9 The push and pull trigger actions

Each push and pull try is announced as a trigger action. The rules below give who sees it locally, how it goes to the server and peers, and how often it repeats [2.05] (client-internals/ledges-push-pull.md#summary).

| Rule | Detail | Source |
| --- | --- | --- |
| local | NPCs at the point see `actionpushed` or `actionpulled` | [2.05] (client-internals/ledges-push-pull.md#summary) |
| server | `PLI_TRIGGERACTION` (38, → §2.4): GINT 0 (no NPC), `GCHAR x*2`, `GCHAR y*2`, the action name, then `,` and the parameter as a decimal string when there is one (`pushed,0`) | [2.05] (client-internals/ledges-push-pull.md#the-trigger-action-on-the-wire) |
| peers | 2.05 also sends it to UDP peers as UDP id 26 (→ §2.9) | [2.05] (client-internals/ledges-push-pull.md#the-trigger-action-on-the-wire) |
| cadence, 2.05 | one try on the 29th blocked step, then every 20 steps (push); every 18 ticks (pull) | [2.05] (client-internals/ledges-push-pull.md#pushing); [2.05] (client-internals/ledges-push-pull.md#grabbing-and-pulling) |
| cadence, 5.x and 6.x | `pushed,0` about 0.55 s after `push` starts, then every 1.0 s; `pulled,1` 0.85 s into a pull | [wire] (protocol/v5v6-lab-play.md) |

## 4.2.10 Water and lava

The water check runs every tick at one point on the body. The rules below give when it runs and what happens on entering and leaving the water [2.05] (client-internals/water-and-ganis.md#water).

| Rule | Detail | Source |
| --- | --- | --- |
| check | every tick, except while the sword swings, while riding, and when the player is not under local control | [2.05] (client-internals/water-and-ganis.md#water) |
| entry point | the switch to `swim` happens on the tick the point (x + 1.5, y + 2) is on a liquid tile; leaving happens when it is off, and `walk` comes back at frame 0 | [live][2.05] (client-internals/player-mannerisms-live.md#swimming-live) |
| entering | when not already swimming: a splash (break effect 5) at the player's position; two more splashes when the player was not walking (a warp or a knock); then swim mode with `swim`, or `lava` when the tile type is 12 | [2.05] (client-internals/water-and-ganis.md#water) |
| leaving | one splash, then back to standing | [2.05] (client-internals/water-and-ganis.md#water) |
| splash sound | `water.wav` at (x + 1, y + 1) from the effect's anchor; every other break effect plays `crush.wav` | [2.05] (client-internals/water-and-ganis.md#break-effect-sounds) |
| swim mode | mode 10: set on a type 11 tile; cannot be hurt; the sword needs no horse | [2.05] (client-internals/decomp-findings-2026-10-24/player-modes.tsv) |
| status bit | while crossing water 1.28 beta 2 sets STATUS bit 0x04 and sends prop 18 | [cap] (client-internals/live-trace-early.md#gserver-128-with-128-beta-2-gserv013) |

Swimming by build:

| Build | Standing still in water | Swim frames | Source |
| --- | --- | --- | --- |
| 1.39 | only the head and a water ring are drawn; the ring keeps alternating, the head stays still | n/a (no ganis) | [live][1.39] (client-internals/player-mannerisms-live.md#notes-per-build) |
| 1.41 | `swim` frame resets to 0 and freezes | not on the wire: the client sends the idle sprite while swimming | [live][1.41] (client-internals/player-mannerisms-live.md#cross-version-table); [lab][1.41r1] (live-runs/client-harness-2026-11-13/README.md#findings) |
| 2.05 rev 2 | keeps animating; does not reset when the player turns | 8 frames × 2 ticks (16-tick stroke) | [live][2.05] (client-internals/player-mannerisms-live.md#swimming-live) |
| 2.22 | keeps animating; the frame resets to 0 at the stop, then runs on | 8 × 2 | [live][2.22] (client-internals/player-mannerisms-live.md#cross-version-table) |
| 5.x, 6.x | unmeasured; `swim` from the first water step, only the head with a ripple, sideways strokes throw splashes | unmeasured | [wire][shot] (protocol/v5v6-lab-play.md) |

### 4.2.10.1 Lava burn

Lava hurts on a slow cycle. The rules below give the test point, the counter and which tiles burn [2.05][inf] (client-internals/decomp-findings-2026-10-28-b/01-tile-type-tests.md#the-default-tileset).

| Rule | Detail | Source |
| --- | --- | --- |
| test | once per player tick, one point, the position plus (1.5, 2), against the lava list (array 3) only; the order of the two offsets is inferred | [2.05][inf] (client-internals/decomp-findings-2026-10-28-b/01-tile-type-tests.md#the-default-tileset) |
| counter | on lava a counter runs 0 to 100 and wraps to 0 on the next tick: one burn every 101 ticks; a tick off lava sets it to 0 | [live][2.05] (client-internals/live-trace-205.md#water-and-lava-live-new4nw); [2.05] (client-internals/decomp-findings-2026-10-28-b/01-tile-type-tests.md#the-default-tileset) |
| burn | half a heart through the hurt routine, with a flag that skips the usual "can be hurt" checks (→ §4.3); reading that call as the hurt routine is inferred | [2.05][inf] (client-internals/decomp-findings-2026-10-28-b/01-tile-type-tests.md#the-default-tileset) |
| tiles | the bright-red lava tile 2882 is swum in (`lava` gani) and burns; the dark-red lava floor 2958 is walked on and burns | [live][2.05] (client-internals/live-trace-205.md#water-and-lava-live-new4nw) |

## 4.2.11 Following links

Links are tested every tick. The rules below give how the client builds the neighbour table and tests links in order [2.05] (client-internals/decomp-findings-2026-10-28/03-edge-links.md#the-levels-neighbours).

| Rule | Detail | Source |
| --- | --- | --- |
| neighbours | on entering a level while a big map is loaded, the client fills a 3 × 3 table of level names round it from the big map's text grid (→ §3.2.5); cells off the grid stay empty; the step is skipped while the `dontconnectlevels` option is on (2.22: unless the map is a gmap) | [2.05] (client-internals/decomp-findings-2026-10-28/03-edge-links.md#the-levels-neighbours); [bin] (client-internals/static-reads-appendix-e-2026-11-20-f.md#the-neighbour-table-builder-and-its-skip-flags-e308) |
| probe | each tick, the player's position plus a per-facing offset in tiles: up (+1.5, +1.0), left (+0.5, +2.0), down (+1.5, +3.0), right (+2.5, +2.0); 2.22 has the same table | [2.05] (client-internals/decomp-findings-2026-10-28/03-edge-links.md#following-a-link); [bin] (protocol/link-probe-offsets-205-222-2026-11-19.md) |
| order | each link of the level in order; the first that fires is taken; offline the client loads the level, online it asks the server | [2.05] (client-internals/decomp-findings-2026-10-28/03-edge-links.md#following-a-link) |

**Settled question, formerly E#308: Link probe offsets and the neighbour-table flag.** Which flag skips the 3 × 3 neighbour table, and whether `PLO_BIGMAP` (171) installs the same grid as `bigmap.txt`, was open; the per-facing probe offsets had already been read (→ the table above). A read of the 2.22 builder, its 2.05 twin and the 171 receiver settled both [bin] (client-internals/static-reads-appendix-e-2026-11-20-f.md#the-neighbour-table-builder-and-its-skip-flags-e308).

| Part | Discussion | Source |
| --- | --- | --- |
| Settled | The table is built only when a map is loaded and the `dontconnectlevels` option (→ §3.9) is off; 2.22 also builds it on a gmap whatever the option says, and skips it while "Generate map" runs unless the map has a `HEIGHTMAP` block. 2.05 rev 2 tests the option alone | [bin] (client-internals/static-reads-appendix-e-2026-11-20-f.md#the-neighbour-table-builder-and-its-skip-flags-e308) |
| Settled | The cell is the level's index in the map list: column = index modulo width, row = index divided by width; the eight cells round it inside the map get names, the centre keeps the current level; a second routine then loads each named neighbour (offline from file, online as a requested level with `PLI_ADJACENTLEVEL`, 35) | [bin] (client-internals/static-reads-appendix-e-2026-11-20-f.md#the-neighbour-table-builder-and-its-skip-flags-e308) |
| Settled | On a level of the loaded gmap the player keeps the gmap and the level's cell; the link routine then skips the probe and the four edge links and switches to the loaded neighbour as soon as the raw x or y leaves 0 to 64, shifted by 64 per cell; a diagonal with no corner level falls back to the vertical, then the horizontal neighbour (→ §4.2.13) | [bin] (client-internals/static-reads-appendix-e-2026-11-20-f.md#cell-coordinates-on-a-gmap) |
| Settled | 171 (and GS1 `setmap`) replaces the big-map file and image names and reruns the same loader that reads `bigmap.txt`, so it installs the same grid; a file not yet held is only requested, and takes effect on a later 171 | [bin] (client-internals/static-reads-appendix-e-2026-11-20-f.md#plo_bigmap-171-and-the-gs1-setmap-command) |
| Verdict | Verified by read on 2.22 and 2.05 rev 2; the best guess (171 fills the same grid) holds | [bin] (client-internals/static-reads-appendix-e-2026-11-20-f.md#the-neighbour-table-builder-and-its-skip-flags-e308) |
| Left over | A lab crossing on 2.22 with a big map installed by 171, and the meaning of the scrambled play-mode value that gates the gmap reload | [inf] (client-internals/static-reads-appendix-e-2026-11-20-f.md#cell-coordinates-on-a-gmap) |

On a big map the client adds four edge links of its own. Each row gives one edge, the condition that fires it and where the player arrives [2.05] (client-internals/decomp-findings-2026-10-28/03-edge-links.md#following-a-link).

| Link | Fires when | Arrival | Source |
| --- | --- | --- | --- |
| west edge: x 0, width 1, destination = west neighbour | probe x ≤ 0 facing left, or player x < -2.5, or (neighbour not loaded) probe in the rectangle | x = player x + 64, y unchanged | [2.05] (client-internals/decomp-findings-2026-10-28/03-edge-links.md#following-a-link) |
| east edge: x 63, width 1, destination = east neighbour | probe x ≥ 64 facing right, or player x > 63.5, or (not loaded) probe in the rectangle | x = player x - 64 | [2.05] (client-internals/decomp-findings-2026-10-28/03-edge-links.md#following-a-link) |
| north edge: y 0, height 1, destination = north neighbour | probe y ≤ 0 facing up, or player y < -3.0, or (not loaded) probe in the rectangle | y = player y + 64 | [2.05] (client-internals/decomp-findings-2026-10-28/03-edge-links.md#following-a-link) |
| south edge: y 63, height 1, destination = south neighbour | probe y ≥ 64 facing down, or player y > 63.0, or (not loaded) probe in the rectangle | y = player y - 64 | [2.05] (client-internals/decomp-findings-2026-10-28/03-edge-links.md#following-a-link) |
| any other link | probe in the rectangle; a probe within 1 tile of an edge (x or y ≤ 1 or ≥ 63) counts only while the player faces out across that edge | the link's new-x and new-y, evaluated as expressions; a missing or `-1` value means `playerx` / `playery` | [2.05] (client-internals/decomp-findings-2026-10-28/03-edge-links.md#following-a-link) |

The rules below complete the link behaviour: the seam between neighbours, the case with no big map, and the editor's defaults [2.05] (client-internals/decomp-findings-2026-10-28/03-edge-links.md#following-a-link).

| Rule | Detail | Source |
| --- | --- | --- |
| seam | an edge link between big-map neighbours keeps the player's exact offset across the seam (east off x 63.6 arrives at x -0.4), whatever its new-x says | [2.05] (client-internals/decomp-findings-2026-10-28/03-edge-links.md#following-a-link) |
| no big map | without a big map, or for a level that is not the neighbour, the link's own coordinates apply, and `playerx` on an east-edge link arrives on the east edge of the destination | [2.05] (client-internals/decomp-findings-2026-10-28/03-edge-links.md#following-a-link) |
| editor defaults | a new edge link gets new-x `0` on the east edge, new-y `0` on the south edge, new-x `61` on the west edge and new-y `61` on the north edge; the other coordinate stays `playerx` / `playery` | [2.05] (client-internals/decomp-findings-2026-10-28/03-edge-links.md#link-records-for-reference) |
| level-entry messages | what the client sends on each level entry is in → §2.4 | [2.31] (client-internals/decomp-findings-2026-10-24-b/03-periodic-ids-2.31.md#pli-46-on-every-level-entry-gchar-1) |

## 4.2.12 Gates that stop movement (2.22, 2.31)

2.22 and 2.31 add flags that freeze the player. The rules below list those gates and note that 2.05 has none [2.22][2.31][inf] (client-internals/ledges-push-pull.md#222-and-231).

| Rule | Detail | Source |
| --- | --- | --- |
| stop gates | walking, the ledge test, the A key and other gameplay code do nothing while either of two server-set flags is on; server messages 176 and 177 set them (→ §2.5.8); reading them as the full-stop messages is an inference | [2.22][2.31][inf] (client-internals/ledges-push-pull.md#222-and-231) |
| connection flag | a further flag on the server connection also stops gani changes, footsteps and the A key; its meaning was not found | [2.22] (client-internals/ledges-push-pull.md#222-and-231) |
| built-in gani gate | `jump.wav`, `stonemove.wav`, the pull sound and footsteps play only while the current gani is a built-in name (→ §4.10); the jump, push and pull still happen under a custom gani; sound names are bare (`jump.wav`) instead of under `sounds/` | [2.22][2.31] (client-internals/ledges-push-pull.md#222-and-231) |
| 2.05 | none of these gates | [2.05] (client-internals/ledges-push-pull.md#222-and-231) |

## 4.2.13 Crossing gmap edges (2.22, 2.31)

A real 2.22 client walked east, south, west and north across a 2×2 gmap of open-grass levels on a lab server; the gmap file format is in → §3.2 [cap] (client-internals/feature-specs/06-gmap-overworld.md#lab-capture-of-a-real-222-client-crossing-gmap-edges-2026-10-24-cap).

| Rule | Source |
| --- | --- |
| Three different "maps" must not be mixed: level links (S→C 1, walking into one sends 0 or 30); bigmap-style server maps (`maps =`, a text grid the server alone uses to know which levels are adjacent); and gmaps (`gmaps =`, `GRMAP001`), where the client walks continuously. The `bigmap =` and `minimap =` options are a fourth thing: overlay settings sent as S→C 171 and 172 at login, and setting `bigmap` breaks gmaps | [srv] (client-internals/feature-specs/06-gmap-overworld.md#three-different-maps-do-not-mix) |
| At login the server sends S→C 49 (x×2, y×2, z+50, cell x, cell y, then the gmap name), `LEVELNAME` (6) with the level and again with the gmap name, 174, 10 and 156 with the gmap name; the client fetches the `.gmap` itself and sends 35 (`i5` modtime + name, 0 on a cold cache) for the three neighbour levels | [cap] (client-internals/feature-specs/06-gmap-overworld.md#lab-capture-of-a-real-222-client-crossing-gmap-edges-2026-10-24-cap) |
| A crossing uses only ordinary props, with no level-warp message: the cell prop (43 or 44) changes in the same props message as the wrapped coordinate (local = global − 64 × cell), and position props go out only on whole-tile steps | [cap] (client-internals/feature-specs/06-gmap-overworld.md#lab-capture-of-a-real-222-client-crossing-gmap-edges-2026-10-24-cap) |
| 2.22 sends flag sets `gr.x` and `gr.y` on every half-tile step carrying the global position (past 63.5) from the server's movement weapon, and re-sends 39 on each crossing; going west, 39 goes at global x 63.5 and the next props carry X = 63.0 and cell 0 | [cap] (client-internals/feature-specs/06-gmap-overworld.md#lab-capture-of-a-real-222-client-crossing-gmap-edges-2026-10-24-cap) |
| The server answers each crossing in one frame: 6 with the new level, 39 (level modtime, only when not cached), 0 (an empty board), 6 with the gmap name, 174, 10, 156 | [cap] (client-internals/feature-specs/06-gmap-overworld.md#lab-capture-of-a-real-222-client-crossing-gmap-edges-2026-10-24-cap) |
| 2.31 sends 46 (`GCHAR 1`) first, then the props with the cell prop and wrapped coordinate, and does not re-send 39 at the crossing (→ §2.4) | [cap] (client-internals/feature-specs/06-gmap-overworld.md#needs) |
| UDP id 24 ("entered level") goes to peers in the 3×3 neighbourhood; the server keeps 39 per level so the next entry can use 30 or 35 with a cached board | [srv] (client-internals/feature-specs/06-gmap-overworld.md#gmap-wire-behaviour-srv) |
