# The walking rule, whole

Date: 2026-10-25. Source: the walking routine of the 2.05, 2.17.1, 2.22 and
2.31 clients (derived; the four agree on every table and constant below).

## One key, one step

The routine is given the key's direction, 0 up, 1 left, 2 down, 3 right, and
runs the step for that direction. With several keys held the steps run in the
order up, left, down, right, each at the position the earlier ones left. The first thing
it does is set the player's facing to that direction. A step is half a tile
times a speed factor (1.0 on foot); the step vectors are (0, -0.5), (-0.5, 0),
(0, 0.5), (0.5, 0). Positions are doubles, in tiles.

The original speed-state questions are answered for **2.05 rev 2** by the
prior [E302 carrying/riding lab](../../protocol/lab-appe-hostb-2026-11-20c.md#walking-speed-on-205-e302)
and [sleep-factor static/lab follow-up](../../protocol/lab-appe-hostb-2026-11-20d.md#walking-speed-factor-04-on-205-e302).
The selected priority is riding, hidden, sleep-slot match, shield power at
least three, then default. Tested carrying and water controls keep factor 1.0;
0.8 belongs to riding and 0.4 to the sleep-slot match. These are prior results,
not a new run or an independent recheck of the state bindings in other builds.

## The probe points

Six points per facing, as offsets from the sprite's top-left, read at the
position the step would reach (table as in `../decomp-findings-2026-10-25-l/
01-walking-body-box.md`):

| facing | the six points |
|---|---|
| up | y + 1.0; x + 0.525, 1.475, 1.525, 2.475, 2.525, 0.475 |
| left | x + 0.5; y + 1.025, 1.975, 2.025, 2.975, 3.025, 0.975 |
| down | y + 3.0; x + 0.525, 1.475, 1.525, 2.475, 2.525, 0.475 |
| right | x + 2.5; y + 1.025, 1.975, 2.025, 2.975, 3.025, 0.975 |

Numbered 0 to 5 in that order. Each point goes through the same blocked test,
which returns blocked or free.

**Point to tile.** A coordinate becomes a tile as `floor(v + 0.0001)`. A point
exactly on a tile line reads the tile that starts there; a value a hair under a
whole number (rounding) reads the tile above it. A tile outside 0..63 is not
read from this level: it is the neighbour in a gmap, or a fixed tile outside a
gmap.

**What blocks a point.** In this order: a list of objects with two flags and a
body box like the player's (subject to a separate test gate); the level's NPCs
that have a blocking shape or image; a list of 1.5 x 2 boxes with an enabled
flag (x + 0.25 to x + 1.75, y to y + 2); the chests (each record x, y to x + 2,
y + 2, edges included, opened or not); then the tile, which blocks unless its
id is in one of the two passable lists of `arrays.dat` (arrays 0 and 1). The
original batch did not identify the first list or the 1.5 x 2 list.

For **2.05 rev 2**, the later published
[E303 producer trace](../static-reads-appendix-e-2026-11-20-c.md#the-two-lists-in-the-205-blocked-point-test-e303)
identifies them as the level's players and bombs respectively. The player test
also requires online state and a clear level condition; either of two player
state flags skips that player. Its enabling flag is temporary movement state,
not a user option: selected routines set it around probes, while the ordinary
walking step clears it after its probes. The exact enabling moves remain open.
The bomb test uses its enabled flag and the stated 1.5 x 2 box.

This reconciles the selected-build identities already marked settled in
`open-questions.tsv`; it adds no native read or runtime result. The earlier
cross-build table/constant comparison above does not independently establish
these producer identities or state gates in the other builds. The remaining
NPC rectangle/per-tile shape and wire-rounding questions stay open.

The tile-list question in this batch's original open list is settled by the
later [2.05 rev 2 tile-type study](../decomp-findings-2026-10-28-b/01-tile-type-tests.md#the-default-tileset):
array 0 is passable and array 1 is liquid; the default-tileset wall test requires
absence from both. This reconciles existing published evidence, not a new
native read or an independent check of those bindings in the other builds.

## Decision

Points 0 to 3 are the step test. If all four are free the step is kept
(and the position is set to the stepped one). If any is blocked it is refused.

## On a refused step

In this order:

1. **Corner nudge.** If point 0 is blocked and points 2, 3 and 4 are free:
   add 0.1 across the edge (+x for up and down, +y for left and right). Else if
   points 0 and 1 are free, point 3 is blocked and point 5 is free: add -0.1.
   The nudge table is the same in all four clients:
   up and down `(+0.1, 0)` and `(-0.1, 0)`, left and right `(0, +0.1)` and
   `(0, -0.1)`. It is added to the stepped position.
2. **Take the step back** (subtract the step vector times the speed factor).
   The nudge stays.
3. **Flush snap, along the facing only**, if the fraction of the coordinate is
   above zero (the fraction is 0 for a value just under a whole number):
   up `y = floor(y)`; left `x = floor(x + 0.5) - 0.5`; down `y = floor(y + 1)`;
   right `x = floor(x + 1.5) - 0.5`. The body's edge ends on a tile line.
   There is no wall test on the snapped position.

When the player is standing on a platform object or has a parent, the snaps are
relative to the parent's position; without one the offset is 0.

## After every step

Accepted or refused: `y` snaps to `floor(y + 0.0625)` if the fraction of y is
under 0.0625 or over 0.9375. The same for x on `x + 0.5`: if its fraction is
out of that band, `x = floor(x + 0.5 + 0.0625) - 0.5`. Then the position is
stored. (A refused step still stores the position: that is how the nudge and
the flush snap move the player.)

## What this means for stopping positions

* Moving left or up, the probe is inside the body box; a body ends with its
  edge on the wall's tile line without any snap.
* Moving right or down, the probe is the tile line one tile beyond the body. The
  step that would put the body's right or bottom edge on a wall's tile line is
  refused (its probe reads the wall tile), and the flush snap then moves the
  body that half tile. Without the snap the body would stop half a tile short.
* A 2-wide body fits a 2-tile gap and not a 1-tile gap.
* Pressing against the end of a wall slides the body round it at 0.1 tile per
  tick: ten ticks to clear one tile.

## Not read

The original push/pull block-probe question is answered by the later
[2.05 rev 2 push study](../ledges-push-pull.md#pushing) and
[pull study](../ledges-push-pull.md#grabbing-and-pulling), carried in manual
sections 4.2.7 and 4.2.8. This reconciles existing static evidence only; it
adds no runtime validation, and the remaining live stopping/rounding questions
are unchanged.

See `open-questions.tsv` for the remaining questions.
