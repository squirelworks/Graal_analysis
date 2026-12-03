# 1st Graal death, hurt, knockback, sword reach and wall test

Date: 2026-11-01. Closes matrix unknown #1 for **1st Graal** (era A). **1.32 stays open** (no decompile; see the end).

Tags: **[bin]** from a static read of the 1st Graal client export (plain behaviour only). The export is the VCL-lossy one already noted in `../../client-internals/early-clients.md`: a few hundred functions, most of them the Delphi library, with the player rules recovered from the routines at the end. Counters are in the 50 ms tick already surveyed for every Delphi build. Where the export's comparisons disagree with themselves, that is called out and not tagged as a number.

Compared with `rules-139.md`. 1st Graal has no AP bar, no ganis, and no later STATUS property.

## Summary

| Rule | 1st Graal | 1.39 (for contrast) | Tag |
|---|---|---|---|
| Hurt lock-out | action mode 3 for 40 ticks; a new hit is refused while that mode lasts | same 40 | **[bin]** |
| Knockback steps | one step per tick while the shared counter reads 39 down to 35 (five steps); twelve probes; a blocked step is undone | same five steps | **[bin]** |
| Knockback direction | baddy/projectile axis steps remain separate; selected sword stores divide the first half-delta component twice by the saved length and leave the second unchanged, rather than enforcing unit length | unit vector; a zero vector becomes one tile east | **[bin]** |
| Hurt drawing | full hurt body while the counter is above 30; odd counters blink to a single frame | pose ~10 ticks, then blink **[lab]** | **[bin]** |
| Sword reach | selected helper, ordinary finite coordinates: 0–4 ahead inclusive; sideways up to 2 inclusive; swing index 6 to 10 | see the [separate 1.39 result](rules-139.md#sword-reach-bin-lab) | **[bin]** |
| Sword power | half a heart, fixed | not a fixed half heart in the later profile | **[bin]** |
| Death | hearts at or below 0: clamp to 0, clear the counter and the action mode, life-state becomes dead | same clamp; then a 30-tick timer | **[bin]** |
| Restart after death | a key, once the shared counter is above 27, reloads `house1.graal` at x 24.5, y 30 with hearts and the heart cap both set to 3 | saved entry, or (30.5, 30) online; hearts to max | **[bin]** |
| Wall test | six probes; a blocked step uses the push counter, which wraps from above 37 back to 18; at 18 a ledge test starts an 8-tick hop | six probes; same 18 / wrap-at-38 push counters | **[bin]** |

## Hurt and knockback **[bin]**

A hit is refused while the action mode is already 3. Sword hits, baddy touches and the projectile hits below all use one entry:

1. If the player is carrying something, that carry is dropped.
2. Action mode becomes 3 and the shared counter becomes 40.
3. Hearts change by the hit's power (negative hurts). Hearts are a fractional count. They do not rise above the integer heart cap. At or below 0, the death path below runs, and it clears the mode and the counter that this entry just set.
4. A knockback step is stored.

The hurt tick then drops the counter by one. At 0 the action mode returns to normal. While the counter is still above 34 after that drop (readings 39 down to 35), the player moves by the stored step. Twelve points, four groups of three, are tested against the block test; if any is blocked, that tick's step is undone.

Walking is also refused during hurt while the counter is still at least 30. Below that, and until the counter hits 0, walking is allowed again but a new hit is still refused.

Drawing, while the counter is above 30, uses the hurt body. An even counter, or any counter still above 34, draws the full hurt frame list; an odd counter at or below 34 draws a single frame. Once the counter is 30 or below and the mode is still hurt, the normal body is drawn, and odd counters again draw only one frame.

Baddy touch and the common projectile hit store an axis-aligned step of length 1 from the attacker's facing: facing 0 decreases Y, facing 1 decreases X, facing 2 increases Y, facing 3 increases X. The selected sword path first stores half the centre-to-centre delta. The direct native follow-up below confirms two successive divisions of the first component by the same saved length, leaving the second half-delta component unchanged. Those stores and the selected attempted-coordinate updates do not enforce a general unit-length vector; this is an operation-sequence observation, not a claim about intended behavior or measured trajectories.

There is no "zero step becomes one tile east" in these stores.

### Selected sword-knockback stores and consumer

[bin] A separate bounded read of the same identity-confirmed input qualifies the pending normalization question. Evidence `FIRST-GRAAL-KNOCKBACK-20261202` identifies the retained source, raw half/zero constants, mode-table binding and selected consumer in the [evidence index](../../docs/evidence-index.tsv). No client, scene, movement fixture or timing experiment was executed.

[bin] The selected producer stores u = 0.5 times the centre X difference and v = 0.5 times the centre Y difference, then saves L = square root of (u times u plus v times v). On the ordinary positive-L path, it divides the stored first component by L, stores that result, reloads the first component and divides/stores it by the same L again. The second component remains v. These are two successive floating operations with separate stores, not a promise of bitwise equivalence to a single algebraic division. A zero L skips the divisions after the initial stores; no eastward unit fallback appears in this selected store path.

[bin] The updater's raw mode table connects action value 3 to a consumer of those same two components. That consumer decrements the counter, clears the action if the counter is no longer positive, and admits the coordinate-update path only when the post-decrement counter is at least 35. It adds the stored first component to X and the second to Y through the already-read direct coordinate setters. Four groups of three probe slots follow; after a nonzero result byte, later slots skip the helper call. A nonzero accumulated flag causes subtraction of the same components through those setters. The helper's collision meaning and floating add/subtract reversibility are not independently established here.

[bin] Thus the selected stored and attempted-coordinate increment is not generally unit length. If the producer's initial counter 40 progresses without intervention, the admitted post-decrement values are 39 through 35: five consumer entries, not a newly measured duration. Other state writers, health/death transitions, probe outcomes and caller scheduling can intervene. This answers G386's selected static unit-length question alongside the edge comparisons; it is not a complete world-motion, cadence, full caller, exceptional-floating-value or runtime contract.

Powers that reach this entry:

- Sword, and a baddy touch: half a heart.
- A baddy touch counts when both axes are within 1 tile of the body centres (player centre at x+1.5, y+2; baddy centre at x+1, y+1).
- Two projectile types (sprites 65 and 261) hurt by half a heart; the other types in that list hurt by one heart. The same 40-tick mode is used.
- An arrow whose sprite is 107 to 110 is blocked, instead of hurting, when its direction is the opposite of the player's facing and the player's sprite index is below 6. Otherwise an arrow hurts by half a heart.

## Sword reach **[bin]**

Another player's swing is tested only while the local life-state is the normal value. The other player's packed sprite keeps the facing in the low two bits and the frame above that. A hit is possible only on frames 6, 7, 8, 9 and 10.

The box is facing-relative, measured between centres (each centre is x+1.5, y+2). The selected exact-input native follow-up below includes both longitudinal endpoints 0 and 4 on every facing, and includes sideways distance 2 for ordinary finite game coordinates. It supersedes the earlier decompiler-based edge uncertainty and the strictly-under-2 wording for this input. The separate 1.39 result is not inferred from this read.

Power is half a heart, not a sword-power scale. 1st Graal's sword does not grow.

### Selected exact-input sword edges

[bin] A direct instruction/data follow-up freshly checks the retained 654,336-byte selected 1st Graal input against the existing identity record. Evidence `FIRST-GRAAL-SWORD-EDGES-20261202` resolves through [the evidence index](../../docs/evidence-index.tsv). The selected caller/helper and raw constants are retained privately; no client, scene or gameplay test was executed.

[bin] Let dx and dy be the receiver centre minus the supplied comparison centre, using the earlier coordinate-unit convention. The selected helper adds 1.5 to both X coordinates and 2 to both Y coordinates. Its explicit four-way facing chain, floating comparisons and conditional branches admit these geometric intervals for ordinary finite game coordinates:

| Encoded facing | Longitudinal interval | Sideways bound |
|---|---|---|
| 0 | −4 ≤ dy ≤ 0 | absolute dx ≤ 2 |
| 1 | −4 ≤ dx ≤ 0 | absolute dy ≤ 2 |
| 2 | 0 ≤ dy ≤ 4 | absolute dx ≤ 2 |
| 3 | 0 ≤ dx ≤ 4 | absolute dy ≤ 2 |

[bin] Thus equality at longitudinal distance zero or four is admitted in all four branches, and equality at sideways distance two is admitted. This is not a cross-build transfer or an independently recovered physical-key/cardinal mapping. Coordinate-unit naming is carried from the earlier study, not newly calibrated here.

[bin] These are the comparison-stage bounds, conditional on the selected caller/helper state and swing-index gates. The earlier normal-life-state discussion retains its prior export scope; this follow-up does not rebuild the full outer caller graph or establish a guaranteed hit whenever the box admits a point. Exceptional floating values, all floating-point states, rendering and runtime behavior remain open. The selected sword-knockback stores and consumer are bound separately above; the edge comparisons alone do not establish them.

## Death and the restart **[bin]**

When hearts fall to 0 or below, the heart write:

1. Clamps hearts to 0.
2. Clears the shared counter and the action mode.
3. Sets the life-state to dead.
4. Notifies the relay object when one exists. The payload was not read. There is no later-style STATUS property on this client, and this path does not spill the inventory.

The dead life-state changes drawing: the tile buffer is replaced by a filled rectangle, and a text panel is drawn. The body uses one fixed sprite (index 157) only once the shared counter is above 27. Before that, with the action mode already cleared, the normal body is drawn.

A keypress while dead restarts the player once that counter is above 27. The same restart also runs for one other life-state (value 4), with no counter test. The key index handled before this test does not restart; the other indexes do. The restart is the new-game setup, not a saved `Graalsav1` entry:

- Level `house1.graal`.
- Position x 24.5, y 30. The second local player is shifted 12 tiles toward increasing X (x 36.5, same y).
- Facing 2 (increasing Y).
- Hearts set to 3, and the heart cap set to 3, whatever the cap was before.
- Carry, counter and action mode cleared.

The later [exact-input static follow-up](../../client-internals/first-graal-death-counter-2026-11-09.md) locates the dead-state updater increment: the shared counter increases while below 30 and then stops. Death clears it to zero, connecting the increment path to the existing dead-sprite and restart-key tests above 27. This supersedes the earlier limited-export gap; it is not a new elapsed-time measurement. **[bin]** No death sound is on this path; this build has no sound engine.

## Wall and walk test **[bin]**

The later [exact-input movement follow-up](../../client-internals/first-graal-movement-2026-11-09.md) supplies the previously unread step/probe/nudge tables. Its static half-tile candidate displacements corroborate, rather than remeasure, the earlier live step result. **[bin]**

The candidate is checked using six ordered points, with probes 0–3 deciding refusal. A blocked attempt undoes the original displacement and snaps the stepped axis; up and down have distinct snapping expressions. The earlier description of free-axis snapping is superseded. A selected one-eighth-tile nudge remains on the free axis and clears the push count. The follow-up gives the exact predicates and constants, without claiming a successful forward step or measured cadence. **[bin]**

The earlier point-test reading remains separately scoped: object boxes, board bounds, coordinates below half a tile and passable-list membership can block. This follow-up does not identify every object list or exceptional gate. **[bin]**

The push counter wraps: a reading above 37 is set back to 18. When the counter is 18 and a ledge-tile test passes, the action mode becomes the hop and the counter becomes 8. The hop then follows a facing table for those 8 ticks and returns to the normal mode. While pushing, once the counter is above 17 and the player is not carrying, the body sprite steps through the push frames.

## What Seihai should change

See `seihai-gaps.md`. Seihai has no era A profile. When one is added, the 1.39 / 2.05 combat row is the wrong default: sword power is a fixed half heart, hurt is 40 ticks with five knockback steps, a killing blow goes straight to the dead life-state, and the death key restarts `house1.graal` at (24.5, 30) with 3 hearts rather than restoring a saved cap. The walk test is already the six-probe, push-counter family.

## 1.32

The 2026-11-01 no-export status is superseded by the published
[1.32 study](rules-132.md#summary), dated 2026-11-12. It reports static readings
for hurt, knockback, death, sword reach and wall/walk tests. This is a reference
to that study, not a new native read or an authenticated binding to a separately
catalogued executable. Its measurements and qualifications remain specific to
its reported input; later First Graal findings above do not fill its gaps.

The [remaining questions](rules-132.md#still-open) include the respawn-heart
value, numeric walk/knockback probe offsets and the one-heart baddy identity;
the study also leaves exact sword-span endpoints untagged. The remaining eras
A–B are not answered by the 1.32 study. **[doc]**

## Still open

- [x] ~~Locate the dead-state counter increment and cap.~~ [Exact-input follow-up](../../client-internals/first-graal-death-counter-2026-11-09.md) establishes the static 0-to-30 progression; wall-clock duration remains unmeasured.
- [x] ~~Resolve the selected sword-box endpoints and unit-length question.~~ [Edge comparisons](#selected-exact-input-sword-edges) and the [stored/attempted knockback sequence](#selected-sword-knockback-stores-and-consumer) answer the static question for this exact input; runtime, cadence and wider caller claims remain separate.
- [x] ~~Read the 1st Graal probe, nudge and step tables.~~ [Static follow-up](../../client-internals/first-graal-movement-2026-11-09.md) supplies exact-input values; 1.39 remains separate.
- [x] ~~Locate a published 1.32 study for the five rule families.~~ [The bounded study](rules-132.md#summary) is available; this does not settle all values or input identity.
- [ ] Resolve the 1.32 study's remaining qualifications above and the rest of eras A and B.
