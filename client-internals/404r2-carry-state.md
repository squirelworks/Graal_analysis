# Windows 4.04r2: native pickup and carrying states

Scope: the supplied Windows x86 carrier labelled 4.04r2. The label is not a
compilation-date measurement. This note restates the research owner's sanitized
handoff `W404-HANDOFF-20261109`; the editor verified that handoff's digest.
Underlying static evidence digests are researcher-supplied and were not
independently checked against raw artifacts by the publication editor.

## Board matching

`[bin]` Sources `W404-NATIVE` and `W404-MECHANIC-TABLES` describe an
attack-linked tile-edit path that requires a complete two-by-two pattern.
Its first pattern and replacement also occur in the pickup path. That pickup
category is the category tested by the bush property. This connects the native
bush board-edit and pickup paths; it is not a captured successful sword cut.

### Selected second-pattern effect path

`[bin]` In the selected recovered-image cut path, a match to the second pattern
passes that same pattern index to a direct helper. The helper creates an entity,
stores the index in it and appends it to the level's selected entity collection.
A selected draw routine reads that stored index to choose a sprite-sequence table
entry. The second index also takes the branch that supplies `crush.wav` to a
separate helper. This binds a selected effect-construction and draw-selection
path, not observed rendering or sound playback. Source: `W404-CUT-EFFECT-20261130`.

`[bin]` The entity constructor copies a shared context initialized from
class-name metadata. The earlier image-handle description of that global was
unsupported and is withdrawn; this path supplies no asset-filename binding.
The second pattern's tile and replacement IDs
agree with the older tall-grass table after accounting for storage order, but
that agreement does not identify this build's image asset. The tall-grass asset
label, complete callback behavior and runtime result remain open. The input is
the recovered original mapped-memory analysis image, with runtime modifications
and repaired section metadata; it is not a pristine on-disk engine.

### Packed effect-piece data and phase path

`[bin]` The selected draw path reads four packed words for the current kind and
phase. Negative words skip submission. For a nonnegative word, the upper sixteen
bits become a numeric selector; the middle and low bytes are sign-extended as
two offset terms. Each offset is multiplied by the exact stored double `0.125`.
The [selected kind-1 data](404r2-cut-effect-kind1.tsv) retains the four phase rows,
four piece slots per row and decoded fields. Each row has three active pieces,
all selecting 24, and one skipped slot. The byte labels deliberately do not
assign physical coordinate units or an asset identity. Source:
`W404-CUT-EFFECT-20261130`.

`[bin]` The creation path initializes the phase counter to minus one. A separately
bound caller walks the same collection used by effect creation and calls the
counter helper, which increments the counter and compares it with the kind's
stored limit. Kind 1 has limit four: the normal sequence reaches zero through
three, then reports completion at four. On that result, the caller removes the
entry and makes a virtual call on that entity. This bounds the selected table
prefix; it does not measure call cadence or guarantee which phases are drawn. The draw
routine itself has no comparison against that upper phase limit, so arbitrary
state and draw/update ordering are not established here.

`[bin]` Submission uses the draw caller's context, separate from the class/property
context corrected above. The selected wrapper and coordinate helper lead to a
consumer that checks the selector against zero through 355, reads four integers
from a table with a sixteen-byte stride and passes them onward. The selected next stage is traced below;
complete coordinate transformation, string-context operations and final painted
output remain unbound. No asset filename or rendered pixels follow from this chain.

The older [2.22 packed-sprite study](baddies-222.md) is separate prior evidence.
The fields, constant and selected prefix above were checked in this recovered
4.04r2 analysis input; they do not establish other-build or pristine-image
equivalence, callback ABI completeness, elapsed timing or runtime graphics.

### Selected clipping and submission boundary

`[bin]` A further retained-source read of the same recovered, runtime-modified
analysis image follows the selected next stage. Its normal path adjusts an
incoming destination rectangle using two global values and a fixed origin,
then tests overlap against two context extents. For a negative destination
origin it advances the corresponding source origin; it trims the requested
width or height at the context's far edge, then applies two context translation
fields. These are selected integer operations, not independently bound screen
units, complete coordinate semantics or general arithmetic-domain validation.
Source: `W404-CUT-EFFECT-20261130`.

`[bin]` Two calls using the supplied string provide numeric extents for a second
set of overlap and clipping operations. Negative source origins move the
corresponding destination origin, and far edges trim the remaining extent.
There is no additional positive-size test visible between these selected clips
and the following branch. This does not establish a universal empty-size
rejection rule, an image filename, successful resource lookup or a safe domain
for every possible argument.

`[bin]` A zero global flag selects a direct helper call with the adjusted
rectangles. The other branch additionally requires a nonzero global resource
value; it constructs a small auxiliary record, calls one resource helper, passes
that record to a separate helper and calls a second helper. This binds the selected branch order,
not a graphics API, resource lifetime, callback success or painted output.
The upstream selector/table and packed-piece observations retain their earlier
scope; no generator, client or renderer was executed for this follow-up.

`[bin]` The two immediate extent wrappers call only nonnull callback slots and
otherwise return zero. The three selected submission wrappers likewise guard
their slots before calling them. Existing exported setters store into those same
five slots; their names distinguish texture-width/height and graphics/panel
submission roles. This establishes slot wiring and guards, not the installed
implementations or complete callback ABI. A zero extent result is not by itself
a universal no-submission guarantee, given the clipping path above. Asset
identity, physical units and painted output remain unproved.
## Pickup, carrying and hiding

`[bin]` Source `W404-NATIVE` separates three state relationships:

- Pickup selects a transitional action and initializes a countdown; a later
  update sets the boolean carrying flag.
- The carried category and the boolean carrying property read different state.
  Selecting the bush category therefore does not by itself establish that the
  pickup transition has finished.
- A carrying action checks the bush and two stone categories, or a carried-object
  pointer, before selecting a hiding-related state and hidden animation.

`[bin]` A movement branch for the hiding-related state starts with a smaller
movement magnitude. Release creates a level carry entity and clears the player's
carry fields, subject to animation-dependent conditions. The separate exit helper
has additional conditions that remain untraced; it is not established as a
universal drop or unhide operation. Source: `W404-NATIVE`.

## Timing and input limits

### Selected pickup-bound field identity

`[bin]` A fresh static read of the retained recovered Windows engine image binds
the script name `playerglovepower` to a getter whose guarded success path returns
the selected object's signed integer field as a number. The pickup path reads
the field at the same object-relative position and increments the value before
using it for its pattern bound. This identifies the selected bound with the
named glove-power field, rather than the separate carried-category field.
Source: `W404-PICKUP-FIELD-20261129`.

`[bin]` The input is an analysis image recovered from an earlier mapped-memory
capture, with reconstructed section metadata; it is not an untouched on-disk
engine. This follow-up reads selected instructions and registration data only.
It does not establish defaults, accepted ranges, all writers, full loop behavior,
equivalence with older glove formulas, or runtime results. No client was run
for this follow-up.

`[bin]` The pickup countdown is initialized to five, but its relationship to
simulation updates, animation frames and elapsed time is unmeasured here.
Neither a five-frame lift nor a 250-millisecond duration follows from that
initial value. Physical key mapping, distance per real-time tick and the
pickup-bound field's runtime behavior were not measured. The selected static
name binding is described above. Source: `W404-NATIVE`.

`[cap]` The Windows startup and offline captures did not verify cutting,
lifting, hiding, throwing, walking or collision. The instrumented offline
transition allocated an adventure object and retained message-loop callbacks;
it did not establish a complete gameplay scene. Sources: `WIN-STARTUP`,
`WIN-OFFLINE` and `WIN-OFFLINE-TRACE`.

The [2.05 carry note](carry-hide-and-glove.md) and
[later Windows lab](../protocol/v5v6-lab-play.md) keep their own timings and
input observations. None is a substitute measurement for this 4.04r2 input.

## Open questions

- [x] ~~Separate pickup action, carried category and carrying flag in the static handoff.~~
  The relationships above establish this distinction.
- [x] ~~Identify the selected pickup-bound field.~~ The named getter and pickup read bind it to glove power in the retained recovered Windows image.
- [ ] Compare older glove formulas only after independently binding each input; defaults, ranges and runtime behavior remain open.
- [ ] Trace the configured physical key-to-action path.
- [ ] Measure simulation, animation and rendering clocks before converting countdowns to time.
- [ ] Capture a complete scene and before/after state for each selected interaction.
- [x] ~~Bind the selected second-pattern index to effect construction and its draw-sequence consumer.~~
  The [selected path](#selected-second-pattern-effect-path) also binds the submitted sound literal.
- [x] ~~Bind the selected packed effect-piece data and phase-counter caller.~~ [Data and path](#packed-effect-piece-data-and-phase-path).
- [ ] Verify the second-pattern image asset and remaining callback behavior
  before publishing a tall-grass identity or runtime result for this build.

Evidence identities and researcher-supplied digests are in the
[source index](../docs/evidence-index.tsv). No raw artifact or private access
path is included here.
