# GS1 queued movement in exact Windows 2.05 rev 2

## Evidence and limits

This static result covers the Windows 2.05 rev 2 executable with researcher-supplied SHA-256 `b0e39a04ca0891d0f02282a113a1cd80ddf7a1880a786c5831f26a452e8cbb08`. Evidence `GS1-MOVE-205R2-20261109-05` is registered in [the evidence index](../docs/evidence-index.tsv). The editor matched the sanitized publication document against its supplied digest; the private nine-file manifest, original instructions and executable were not independently inspected. Their verification is researcher-reported.

`[2.05][bin]` The researcher freshly crosschecked selected original instruction regions and reports nine frozen private files verified. No new client execution occurred. Scheduling frequency, catch-up, complete collision eligibility, nonfinite/overflow inputs, later event execution and bits outside this consumer remain unmeasured.

## Queue construction

`[2.05][bin]` A move record is relative to an endpoint accumulated from the actor's current position and prior queued displacements. The low two option bits choose replacement: 0 clears; 1 clears when the queued endpoint is more than five Manhattan units from the actor; 2 and 3 retain the queue. At least 100 existing records forces clearing. Start calculation precedes clearing, so clearing can reposition the actor to that calculated start.

## Consumer progression

`[2.05][bin]` The first consumer update places the actor at the recorded start. For a movement calculation, remaining duration divided by 0.05 is converted with biased floor: floor(value + 0.0001) for ordinary finite in-range values. Each remaining displacement is divided by that integer, then the applied displacement and 0.05 are subtracted from the record. This does not measure a 20 Hz scheduler.

`[2.05][bin]` A nonpositive integer bypasses the normal collision probes and takes completion. Remaining duration below 0.0001 also completes: set the recorded endpoint and remove the record. A sub-step duration can therefore bypass those probes on its first consumer update; the command itself does not synchronously finish it.

## Options and collision

| Option | Observed consumer behavior |
| --- | --- |
| 16 | Face the dominant displacement axis; ties choose vertical. Probes use the resulting facing. |
| 4 | Invoke broad blocking, temporarily making the moving NPC nonblocking to exclude itself. The query includes remote players, NPCs, bombs, a chest-backed object collection, tiles and a conditional local-player body test. Selected chest-list and wrapper gates are traced below; full eligibility remains partial. |
| 32 | Use the terrain-category predicate also reached by the `onwater` expression, corroborated by its name record and evaluator instructions. Classic-board tile IDs from 64 up to but not including 288 (64 ≤ id < 288) qualify; another board path uses a membership table. This is not a generic wall query. |
| 8 | Queue `movementfinished` on normal completion or collision cancellation, without directly running its body. |
| 64 | Select automatic character animation as described below. |

`[2.05][bin]` Character probes are direction-specific points at the body edge. Other actors derive a point from image/shape dimensions converted from pixels to tiles. This is one facing-dependent point test rather than swept-box collision. A collision discards the whole queue and leaves the attempted displacement unapplied.

`[2.05][bin]` For option 64, water chooses water animation. Otherwise an empty queue or displacement below the comparison tolerance on both axes selects idle. Displacement at least half a tile on either axis selects walking; smaller movement selects the slower variant. A special character profile supplies its own animation names. Asset availability and playback timing were not checked.

## Selected animation progress after selection

`[2.05][bin]` A separate follow-up freshly read the exact retained executable's animation setter, complete selected updater and rendering index path. Evidence `MOVE-ANIMATION-205R2-20261129` is registered in [the evidence index](../docs/evidence-index.tsv). This is a selected instruction-path result, not a full animation-file parser, caller census or playback measurement; the older nine-file verification attribution above is unchanged.

`[2.05][bin]` The move consumer's automatic-animation selection calls a setter with empty auxiliary text. That setter retains the old resource for comparison and can leave its two progress fields untouched when the selected old/new resource-name and resource-flag checks take the preservation branch. A different branch zeros both fields. Resource lookup and the setter's other calls are not guaranteed to succeed by this reading.

`[2.05][bin]` The selected updater and rendering path bind those fields more narrowly: one indexes the current resource's entry list; the other counts admitted updater calls within that entry. The updater first rejects a missing resource or a selected resource-name match. It corrects a negative entry index to zero and an index at or beyond the list count to the last index; an empty list then exits. For a remaining entry, it increments the within-entry counter once.

`[2.05][bin]` After intervening per-entry event processing, the updater compares the counter with that entry's stored threshold. Below threshold it retains the index and counter. Otherwise it advances the index and resets the counter to zero. If that reaches the end, one resource flag wraps the index to zero. Without that flag, a nonempty stored successor name invokes the animation setter with empty auxiliary text; absent a successor name, it retains the last index. The selected rendering path uses the same resource and entry index, after its own null and range guards.

`[2.05][bin]` These are call-count and entry-selection transitions, not elapsed seconds. The selected updater contains event-processing calls before its final threshold comparison, so this description does not assert absence of callback side effects or re-entry. Its callers, real cadence, asset-defined thresholds, visible restart behavior and correspondence to flags in other editors/builds remain open. The earlier movement-step lab does not establish this animation updater's frequency.

## Selected chest-list blocking and wrapper gates

`[2.05][bin]` A further selected read identifies the formerly unnamed collection in this broad point query. The level text reader constructs a record for `CHEST`, parses its coordinate fields and appends it to the same list that the point query scans. The selected writer iterates that list with a `CHEST ` prefix. These producer, consumer and raw-literal bindings are retained under `MOVE-CHEST-BLOCKING-205R2-20261129` in [the evidence index](../docs/evidence-index.tsv); no client execution occurred.

`[2.05][bin]` For ordinary finite coordinates, the selected list query returns the first record whose closed rectangle contains the point: from its stored x through x + 2, and y through y + 2, including the edges. The extent is bound to the original stored floating constant. It returns a negative result when no record matches. This selected query does not test an opened-state field; that is not a claim that every opened chest remains present, blocks in every other path, or behaves the same in other builds.

`[2.05][bin]` The move option-4 wrapper first requires both the supplied local-player pointer and a resolved level to be nonnull. On its selected normal path it saves the moving actor's self-exclusion byte, sets it, sets a separate shared query byte, runs broad blocking, restores the actor byte and clears the shared byte. This reading does not establish exception-safe restoration or all aliasing/callback effects. The level resolver itself has an alternate context-selection branch; it is not assumed to always select the actor's own stored level.

`[2.05][bin]` Only if broad blocking returned false does this wrapper consider the separate local-player body test. That call additionally requires a nonzero actor flag and equality of the actor and supplied player's selected level/context fields. The flag's complete producer/meaning and the body predicate's full geometry remain separate. Other collection eligibility, complete numeric-domain behavior, runtime collision and all other broad-query callers remain open.

- [x] ~~Identify the chest-backed list and selected option-4 wrapper gates.~~
- [x] ~~Bind the selected animation entry index, update counter and end-of-list transitions.~~
- [x] ~~Decode the bounded 2.05r2 move queue and option consumer.~~
- [ ] Measure caller scheduling frequency/catch-up and later event execution.
- [ ] Complete the remaining actor/collection collision predicates and option/state coverage.
- [ ] Establish overflow/nonfinite behavior and animation timing.
