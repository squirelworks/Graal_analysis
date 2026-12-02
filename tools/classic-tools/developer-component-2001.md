# The 2001 Windows developer component

The installer describes Developer `1.0.0-3` as a component alongside separate
Executable `2.0.3-0`, Main, Levels and Sounds components. The developer component
version therefore does not identify a main client executable version. The level
generator in this component declares executable version `1.0.0.0`. These are
embedded declarations, not authenticated release dates. **[doc][bin]**
Evidence: `DEV-COMPONENT-DOC`, `DEV-COMPONENT-STATIC` in
[`docs/evidence-index.tsv`](../../docs/evidence-index.tsv).

## Contents and purpose

Two container representations have the same eight regular-file payloads by
complete size and digest comparison. They contain an animation editor, an image
converter, NPC-programming documentation, and an image-to-level generator with
help and example images. Neither complete inventory contains a main client, RC
or NC executable. This establishes the component's tool-and-document composition;
it does not establish undocumented behavior of its programs. **[file]**

All three executables are Windows PE32 images for x86. Their complete standard
import tables contain no socket-library imports and have no delay-import entries.
Dynamic library loading is present, so this observation does not establish that
the programs never access a network. No runtime network behavior is established
by this reading. **[bin]** Evidence: `DEV-COMPONENT-STATIC`.

## Generator help and interface

The bundled help identifies its revision as 6 May 2001. It specifies GIF or
8-bit PNG input, with width and height each 64 times the desired level count.
It describes generating linked levels and an editor map, and reading existing
levels to add objects on a later pass. These are documentation claims; the
help alone does not establish the selected writer or merge behavior of this executable.
**[doc]** Evidence: `DEV-COMPONENT-DOC`.

Its thirteen colour rows include light green (181, 239, 189) for green trees or
forest, and dark red (196, 0, 0) for red trees. The red-tree row is absent from
the twelve-row December 2000 contract in
[`graal-level-gen.md`](graal-level-gen.md#what-the-operator-does). The help change
alone does not prove that the generator implements a distinct red-tree branch or
establish its tiles, stamps or colour tolerance. Preserve the older contract
when implementing the older build. **[doc]**

The embedded form declares a Generate World action, map-image and output-folder
controls, and an image chooser advertising PNG, MNG and GIF. MNG is an interface
declaration beyond the help's stated input formats; successful MNG decoding or
generation has not been established. Form resources identify a Delphi/VCL
interface, without establishing the compiler version or architecture of any main
client. **[bin]** Evidence: `DEV-COMPONENT-STATIC`.

## Selected static generation path

The form event and a four-entry published-method table agree on the Generate
World handler. Its selected instructions read three form fields, append a
backslash to one nonempty string value when needed, and call a generation
routine. This is a static action path, not an observed button press or successful
generation. **[bin]** Evidence: `DEV-GENERATOR-PATH-STATIC`.

The generation routine derives level counts from two loaded image dimensions
divided by 64. It calls the same colour-mask stage separately with the forest
selector and the red-tree selector. The mask stage calls a classifier with a
thirteen-entry colour table. Its forest entry is (181, 239, 189); its red-tree
entry is (196, 0, 0). The classifier sums the absolute differences in the three
colour channels and accepts totals strictly below 32. A negative pixel index is
rejected. This establishes a reachable red-tree colour-classification path. The later
[selected mask and stamp mapping](#selected-red-tree-mask-and-stamp-mapping)
binds the six-neighbor conditions and eighteen ordered stamp calls; native
output, rendered appearance and merge effects remain unverified. **[bin]**
Evidence: `DEV-GENERATOR-PATH-STATIC`.

The selected initializer assigns constructed names ending in `.graal` to level
objects. The generation routine later enumerates those objects into a serializer.
That serializer branches on the `.nw` extension; its other branch writes the
eight-byte `GR-V1.03` signature to the supplied stream. Thus the generated-name
path selects the classic signature branch, subject to the level name remaining
unchanged. The selected existing-level reader entry is bound below; name
preservation through all intervening helpers is not established.
This distinguishes the selected writer from the other format strings in the
image; it does not establish successful file output or runtime acceptance.
**[bin]** Evidence: `DEV-GENERATOR-PATH-STATIC`.

These are selected instruction and data-flow reads, not a whole-program control
flow proof. Dynamic stream dispatch and unresolved helpers limit the reading.
Successful MNG loading remains unverified. The older twelve-colour build contract
is unchanged by this evidence about the developer component's generator.

A separate caller-seeded analysis of the generation routine corroborates its
dimension scaling and staged call order, including the two colour-mask calls.
The routine boundary was supplied from the independently validated direct call
and instruction body; it was not automatically discovered or recovered as an
original symbol. This analysis covers the generation routine, not the internal
classifier or serializer bodies read above. **[bin]** Evidence:
`DEV-GENERATOR-SEEDED-ROOT`.

That function body excludes an exception-handler region and contains one
unresolved indirect call. Its recovered call relationships are therefore partial.
Untruncated value-flow within the selected body does not establish cross-function
effects, exception behavior, successful image loading or native generation.
**[bin]** Evidence: `DEV-GENERATOR-SEEDED-ROOT`.

## Selected image-factory extension choice

The generation path supplies its stored input-image name to a factory and
retains the returned object. The selected factory applies the existing extension
helper, folds ASCII uppercase letters to lowercase, then tests whole-string
equality with `.gif`. A match selects one object-construction path; other results
select a second path. Both receive the original input string. On the shown
normal cleanup continuation, the factory returns the chosen constructor's result.
This establishes the filename-derived choice only; content recognition and successful decoding remain unproved.
**[bin]** Evidence: `DEV-IMAGE-FACTORY-20261202`.

The selected fallback constructor creates a temporary object and passes the
input string to a helper on it. A second helper's positive result admits a
virtual operation on the constructed image object with that temporary object;
a nonpositive result takes the separate cleanup/helper path. The helper and
virtual implementations remain unreviewed here. Their filenames, formats,
exceptions, allocation and I/O effects must not be inferred from this gate.
In particular, the non-GIF branch does not establish MNG recognition or loading,
and the chooser's MNG label remains an interface declaration rather than a
successful decoder result. No image loading, generation or rendering was executed.
**[bin]**

## Selected existing-level reader boundary

The initializer assigns its generated name to a level object, constructs a path
from the output directory and that generated name, and checks for an existing
file. On the selected existing-file branch it passes that path through a stream
helper, then passes the resulting stream and the same level object to the reader.
This is a selected normal call path, not an observed successful load. **[bin]**
Evidence: `DEV-EXISTING-LEVEL-READER-20261129`.

The reader's selected header path reads eight bytes from the stream. A match to
`GLEVNW01` selects its text-level reader; otherwise it takes the classic reader
path, with a separate comparison recognizing `GR-V1.02` and `GR-V1.03`. These
branches inspect content rather than the object's filename extension. They do
not establish rejection of every unknown or short header, full format decoding,
or accepted malformed-input behavior. **[bin]**

The complete selected normal bodies of the main reader and its text-level
reader contain no direct write to the original level object's filename field.
The main reader forwards that object to the text reader; their other explicit
uses select board storage and collections. Writes to similarly positioned fields
in newly constructed records are not direct filename writes. The selected text
board-store helper performs one indexed tile write and makes no further call.
This is a boundary on explicit pointer flow, not proof that delegated collection,
stream or other helpers cannot affect the object through aliases. Exceptional
paths and later generation helpers are not covered by that observation. **[bin]**
Evidence: `DEV-EXISTING-LEVEL-READER-20261129`.

The later write stage retrieves an object from the current level collection,
passes it to the serializer, and then reads that object's current filename for
the output path. The selected serializer gate uses the current `.nw` extension,
as described above. This separates content-based read selection from name-based
write selection; it does not prove the generated name remains unchanged across
loading or other generation helpers, nor that arbitrary input names are retained.
Dynamic stream effects, merge correctness, exception paths and native file output
remain open. No generator was executed for this follow-up. **[bin]**

## Selected writer extension comparison

A further finite static audit of the same exact level-generator input follows the serializer's extension-selection call chain. Fresh executable and literal checks match the retained input; each byte of the selected extension, lowercase and whole-string-comparison helper spans was also matched to that executable. Evidence: DEV-WRITER-EXTENSION-20261202. **[file][bin]**

After its non-null output-argument gate, the selected serializer obtains the current name's extension through a helper, converts ASCII uppercase letters in that result to lowercase, and compares the complete resulting string with `.nw`. Equality selects the previously described text writer and bypasses the classic branch. A different result enters the already described branch requesting output of the eight-byte `GR-V1.03` signature. The new observation is the explicit ASCII normalization and whole-result comparison, not a new format-support finding. **[bin]**

This comparison does not establish arbitrary path parsing, Unicode case folding, global filename equivalence, name preservation, complete serialization or successful stream/file output. Its scope is the selected extension-result dispatch in this writer; G339 remains partial. No original program or authored filename was executed. **[bin]**

## Selected text-board construction

The selected `.nw` serializer branch reaches a separate text writer in the
exact retained level-generator input. With a nonnull output receiver, it starts
an accumulated string with `GLEVNW01` and LF. Two counters enumerate rows and
columns from zero through 63. Each row begins `BOARD 0 `, the row counter passed
to an integer formatter with `%d`, then ` 64 0 `. The general formatting engine
is not independently specified here. **[bin]**
Evidence: `DEV-TEXT-BOARD-WRITER-20261201`.

For each row-major index `row*64 + column`, a selected getter loads an unsigned
sixteen-bit board entry. The writer obtains two character-table indices in this
order: `(entry >> 6) & 63`, then `entry & 63`. The retained image's initialized
pointer chain resolves to the ordered alphabet A–Z, a–z, 0–9, `+`, `/`, followed
by NUL. Each selected byte is supplied as a one-character string, the pairs are
concatenated after the prefix, and each row ends with LF. This constructs the
selected 64 rows of 64 pairs; bits above the stored word's low twelve are not
represented by these two indices. It is not arbitrary sixteen-bit losslessness.
**[bin]**

After the board and separate collection-record paths, the accumulated byte count
and string data are passed to the supplied output object's virtual method.
That binds construction and dispatch, not successful file creation/write,
durable output, native roundtrip or complete text-record grammar. The earlier
`.graal` generated-name/classic-signature path and its filename-preservation
qualification are unchanged: studying this conditional `.nw` branch does not
make it the default generated output. **[bin]**

This is exact-build static evidence. Dynamic table mutation, allocation/error
paths, full formatting/stream effects, filename preservation and runtime output
remain open. The initialized alphabet here does not identify the separately
studied Mac reader's mapping or a later client's table. No generator or file
experiment was run for this follow-up. **[bin]**
## Selected text-board reader

The same exact generator has a separately traced `BOARD` reader branch. After
removing the command token, it requires at least five remaining items. It passes
items zero, one and two through its integer-conversion helper as column, row and
width, and takes item four as the encoded tile string. The selected branch does
not read item three, the layer position in the writer's row layout. This is not
a claim about other readers or complete tokenization/numeric grammar. **[bin]**
Evidence: `DEV-TEXT-BOARD-READER-20261201`.

The selected signed comparisons require column and row from zero through 63, positive
width, column plus width at most 64, and an encoded string length at least twice
the width. The sum and doubling are machine-width arithmetic; these checks are not a mathematical bounds guarantee for all inputs. For each pair, the reader looks up each character through the same
initialized alphabet pointer chain described above, subtracts one from each
lookup result, and leaves the row branch if either result is negative. It
combines the first index shifted left six bits with the second index and writes
the resulting sixteen-bit tile at `row*64 + column + pair_index`. **[bin]**

Stores occur inside that pair loop, before later pairs are checked. A later
failed lookup therefore exits after the earlier stores; the selected branch has
no row-wide rollback. It consumes only the requested number of pairs, rather
than requiring the string length to equal that number. These are selected normal
instruction paths, not a native roundtrip, complete input-domain validation or
proof of dynamic alphabet invariance. Overflow, conversion failure/recovery,
delegated helper behavior and file-output success remain open. **[bin]**

## Selected non-board record lifecycle

Evidence: `DEV-TEXT-RECORD-LIFECYCLE-20261201`.

For LINK, the selected reader constructs a record and calls a dedicated parser before submitting it to the link collection on normal return. That parser requires a nonnull list with at least five remaining items; its shorter path calls error-construction and exception helpers with `Wrong link data!`. Item zero passes through a separate name helper, and items one through four pass through a floating-conversion helper into four fields. Optional items five and six supply destination-coordinate strings; an absent item defaults to `-1`, and exact `-1` is replaced with `playerx` or `playery` respectively. Full name conversion, numeric grammar and exception outcomes are not established. **[bin]**

The same exact generator's selected text reader handles active SIGN and NPC blocks before ordinary command dispatch. After removal of the command token, a SIGN header needs at least two remaining items to allocate a pending record and pass its two coordinates to the integer helper. An NPC header needs at least three to allocate a pending record: its first item supplies the image string unless it is `-`, and the next two pass through a floating-conversion helper into coordinate fields. These are call/store observations, not complete numeric grammar or exception-recovery rules. **[bin]**

The selected SIGN and NPC branches set their block-active flags even when those item-count gates prevent allocation. Thus insufficient fields do not by themselves prove whole-file rejection or immediate return to command parsing. While active, SIGN body lines are appended with LF only when a pending record exists. NPC body lines accumulate with LF separately. Their selected end-marker comparisons lead to different finalizers: SIGNEND submits a nonnull pending sign to its collection; NPCEND passes accumulated text through another helper, assigns its result to the pending record and submits that record to its collection. Both then clear their selected pending state. **[bin]**

The selected normal loop-exit path instead calls cleanup on nonnull pending SIGN/NPC records without the collection submissions shown at their terminators. This is a boundary on explicit calls, not a complete EOF/I/O contract or proof about destructor side effects, universal memory ownership, all malformed blocks or other format readers. A nested command-looking line remains governed by the active block branch; full end-marker normalization, delegated helpers, exception behavior and native roundtrip remain open. **[bin]**

## Selected classic packed-board consumer

Evidence: `DEV-CLASSIC-BOARD-CONSUMER-20261201`.

The same exact generator has a separate packed-board consumer on the selected classic-reader path. Its caller supplies a token width of thirteen after the selected `GR-V1.02` or `GR-V1.03` header comparison; the other selected path supplies twelve. This does not establish acceptance of every other header. The consumer requests bytes until its bit reservoir holds that width, adds each byte shifted by the current buffered-bit count, extracts the low-width token and shifts the reservoir right. The selected body does not test the stream call's read-success result. **[bin]**

A token with its highest selected-width bit set takes the control branch. It sets the repeat count from the low eight bits; a set bit of value 256 also sets the pair flag. Absence of that bit does not explicitly clear an earlier pair flag. For a data token, count one takes priority and writes one sixteen-bit tile at the current linear index, then advances that index; this path does not explicitly clear the pair flag or saved-first state either. **[bin]**

Otherwise, the non-pair path writes the current data token for the selected positive repeat count, advancing after each store, and resets the count to one. The pair path first saves a data token when none is pending; the next data token writes the saved/current pair for the selected positive repeat count, advancing by two per pair. After that selected group it clears the pending token and pair flag and resets the repeat count to one. These are incremental stores, not a whole-board transaction or a complete control-sequence grammar. **[bin]**

The outer continuation test compares the linear output index with 4096 after each selected iteration. There is no separate row delimiter in this consumer, and the pending token's internal minus-one state is not an established file-EOF token. The outer threshold is not a per-store bound: a repeat group can cross it before that test. Full stream exhaustion/error behavior, arbitrary control sequences, other readers, native acceptance and roundtrip remain open; no original generator was executed. **[bin]**

## Selected red-tree mask and stamp mapping

The selected root calls the colour-mask builder with the red-tree selector,
then the red-tree stamp stage. For ordinary positive level counts, the mask
dimensions cover the world in six-tile steps, rounded up. At mask position
`(i,j)`, let `s = -1` for odd `j`, otherwise `s = 0`, and let the tile
origin be `(a,b) = (6*i + 3*s - 1, 6*j)`. The mask requires the sample at
`(a+4,b+2)` to match the selected colour. It scans an eight-by-ten sample
rectangle from that origin; a nonnegative sample matching neither selector zero
nor the selected colour excludes the cell. Negative sampler results do not
themselves exclude it. These are selected static predicates, not measured image
decoding or generation results. **[bin]** Evidence: `DEV-RED-TREE-STAMPS-20261129`.

For an active cell, six neighboring mask cells select the stamps. Left and right
are `(i-1,j)` and `(i+1,j)`. On either adjacent row, the left neighbor is
`(i+s,j-1)` or `(i+s,j+1)`, and the right neighbor is one position farther right.
Out-of-range neighbors are treated as absent. The complete selected call order,
conditions, offsets from `(a,b)`, dimensions and row-major tile values are in
the [eighteen-stamp numeric companion](developer-red-tree-stamps.tsv). Every
active cell begins with a six-by-five base stamp; edge and corner stamps then
depend on these neighbor values. Overlapping selected writes occur in that
order; this is not an assertion that all writes are disjoint. **[bin]**

The shared stamp helper reads width and height from each selected table, clips
destinations to the world rectangle, and skips negative tile entries. It maps
each remaining destination to its level and local 64-by-64 cell, then writes
the tile's low sixteen bits through the selected setter. A negative entry is a
skip, not a tile assignment or a new passability classification. This completes
the selected static mask/neighbor/stamp mapping only. Native file output,
rendered appearance, image-loader behavior, merge effects and exceptional paths
remain unverified. No generator was run for this follow-up. **[bin]**

## Selected animation flag read and write paths

The animation editor from this exact component has a selected text-reader path
for `LOOP`, `CONTINUOUS`, `SINGLEDIRECTION` and `SETBACKTO`. The paired component
representations contain the same editor bytes; no grammar from a later editor
is transferred here. This is a bounded instruction and literal-data read, not
an executed import or save. **[bin]** Evidence: `DEV-ANIMATION-FLAGS-20261129`.

On the selected read path, the three flag keywords set separate Boolean fields.
The single-direction case also changes a local direction-count value from its
initial four to one. The `SETBACKTO` branch checks whether an argument remains
after the keyword was removed, then copies the first remaining token into its
target string. The selected line splitter trims bytes at or below ASCII space
from both ends, splits at the first literal space, and trims the remainder before
continuing. Its complete selected body has no quote-state branch: a space inside
quotes is still a separator on this path, and adjacent or edge spaces do not
produce empty tokens. Interior non-space control bytes are not established as
delimiters by this space search. This binds the first-argument behavior above,
not a general quoted-string grammar. Malformed input, repeated-command
precedence and downstream playback behavior are not established. **[bin]**

The selected reset helper clears those three fields and the target string before
the reader processes its lines. The writer checks the same fields independently
and submits enabled keyword lines in `LOOP`, `CONTINUOUS`, `SINGLEDIRECTION`
order. It submits `SETBACKTO ` plus the target only when the string length is
positive. Thus these flags are not a mutually exclusive writer choice. **[bin]**

The selected tail submits `ANIEND`, then dispatches the assembled line list
with the object's filename. The [selected recorded-class output path](#selected-line-list-output-dispatch)
now binds text/stream methods and imported I/O calls, without an executed save
or a successful-disk-write guarantee. No complete animation/movie grammar, timing, renderer or runtime
round-trip claim follows from these selected branches. **[bin]**

## Selected sprite, default and frame serialization

The same exact editor's retained reader and complete writer provide a further
bounded format reading. This establishes selected in-memory fields and assembled
text lines, not a successful import/save round trip. The generic animation
syntax in [the GANI reference](../../formats/gani.txt) is prior documentation;
the observations here bind this particular editor and do not transfer the
later movie editor's grammar. **[bin]** Evidence: `DEV-ANIMATION-FRAMES-20261129`.

The selected `SPRITE` reader stores an integer identifier, an image string,
four further integer fields and an optional descriptive tail. The writer
enumerates that same sprite collection in order and assembles those fields
after `SPRITE `. It left-pads the identifier and four integer strings to
minimum lengths of four, and the image string to a minimum length of fifteen,
with separate spaces between fields. These are minimum string lengths, not
truncation or maximum accepted field sizes. The descriptive tail is appended
without a new quoting/escaping operation on this selected path. The selected
declaration reader and numeric-conversion boundary are traced below; this writer
does not establish a complete input grammar. **[bin]**

The writer visits eight parameter-default slots and five attribute-default
slots in ascending order. A nonempty slot produces `DEFAULTPARAM` or
`DEFAULTATTR`, its one-based slot number, a space and the stored text. Empty
slots produce no such line. In contrast, it submits both `DEFAULTHEAD ` and
`DEFAULTBODY ` plus their stored strings unconditionally, including when those
strings are empty. The reader bounds are independently traced below; these
writer bounds alone are not proof of a universal native resolver limit. **[bin]**

After `ANI`, the writer enumerates the stored frame collection, then each
frame's stored direction lists. It does not select a fixed one-or-four row
count at this writer point. Within a direction row, placement groups are
separated by comma and space. A bound sprite pointer selects its stored
numeric identifier; otherwise a positive parameter slot selects `PARAM` plus
that number, then a positive attribute slot selects `ATTR` plus that number.
That is the shown priority if several fields are populated, not a claim that
the reader normally constructs all those fields at once. The selected reader
stores the reference choice and two following integer fields in the same
placement objects. **[bin]**

The reference string is left-padded to at least four positions; each of the
two following integer strings is left-padded to at least three. Longer strings
are retained on this path. After a frame's direction rows, a separate stored
text field is assigned through a temporary string-list interface and its lines
are submitted to the output list, followed by an empty separator line. This is
line-list carry, not byte-for-byte text preservation, recovered timing or a
complete `WAIT`/`PLAYSOUND` grammar. The existing `ANIEND` and virtual output
boundary above remains unchanged; graphics, playback and durable output are
unproved by this static reading. **[bin]**

### Selected SPRITE image-string token boundary

The selected writer copies the sprite's stored image string into its padded
field without adding quoting or escaping. The same selected reader builds its
argument list by splitting at literal ASCII spaces, then copies only the
second remaining token into the image field. Quotes have no grouping role in
that splitter. Thus a stored image string containing an internal ASCII space
is emitted into multiple positional tokens on this path; these selected paths
do not guarantee preservation of that string as one image value. This is a
conditional static comparison, not an executed round trip or a finding about
valid filesystem names, image lookup, subsequent numeric-conversion recovery
or successful output. **[bin]** Evidence: `DEV-ANIMATION-FRAMES-20261129`.

### Selected signature and resource-result boundary

The selected normal output-list construction has no dedicated submission of a `GANI0001`
or `GANI0002` signature line. Its explicit submissions start with the sprite
collection when nonempty, then the flags/defaults and `ANI` body described above.
This is a local output-construction observation: stored frame text is also
carried, and the list constructor and virtual output implementation are not a
proof that these bytes can never occur in a saved file. **[bin]**

After loading its selected input, the reader initializes the outside-ANI state
and enters the same line loop; this selected path has no separate first-line
version-discriminator comparison. At its selected result-assignment gate it assigns the
constructed animation to the initially empty result local only when its frame
collection has at least one member;
otherwise it frees the resource without that assignment. A later exact-input
static read now covers the previously missing normal return continuation. When
that continuation is reached after the shown cleanup calls, it reloads the
result local into the return register and returns: the initially zero result
or the constructed animation assigned at that frame-count gate. This binds
the selected normal returned value, not just a local assignment. Cleanup
completion, exception recovery, whole-file validation and successful loading
of any particular file remain unproved. It must not be transferred to the separately attributed movie
editor or used as a universal GANI version detector. **[bin]**
Evidence: `DEV-ANIMATION-FRAMES-20261129`.

### Selected SPRITE declaration reader

After removing the command token, the selected `SPRITE` branch requires at
least six remaining tokens before allocating a record. Fewer tokens go to the
common line cleanup. The first token becomes the integer sprite identifier,
the second becomes its image string, and the next four become ordered integer
fields. The selected successful-conversion path has no additional local sign,
positivity or rectangle-consistency check before storing those fields and
appending the record. Their graphics units and downstream consumers are not
rebound here. An optional seventh token starts the descriptive tail; this is
separate from the writer's minimum padding. **[bin]**
Evidence: `DEV-ANIMATION-FRAMES-20261129`.

All five required numeric fields use the same converter. Its selected numeric
leaf has decimal/sign and hexadecimal-prefix branches, end-of-string checks
and overflow/status branches. A successful status returns the parsed integer;
an unsuccessful status constructs an error and enters exception dispatch. This
is not a default-zero fallback. Downstream catches, cleanup of a partially built
record and the resulting line or whole-file outcome are not established. No
runtime acceptance examples, complete numeric-domain guarantee or other-build
grammar follows from this static path. **[bin]**

### Selected default-header readers

The selected `DEFAULTHEAD` and `DEFAULTBODY` branches compare the complete
command token. With an argument, each uses only the first remaining token;
extra tokens are not joined. With no argument, the branch explicitly clears
its stored field. This is a reader operation, separate from the writer's
unconditional header lines. **[bin]** Evidence: `DEV-ANIMATION-FRAMES-20261129`.

`DEFAULTPARAM` and `DEFAULTATTR` instead match a command-token prefix and parse
the numeric suffix using the previously described integer converter. A value
token must remain before that conversion is attempted. After subtracting one,
the selected guards admit indices zero through seven for PARAM and zero through
four for ATTR. An admitted slot receives only the first remaining value token.
A missing value or a successfully converted out-of-range index leaves the slots
unchanged at that branch; failed conversion follows the error-dispatch path,
without a default slot. This is not a single-character digit grammar or a claim
about downstream exception recovery. **[bin]**

The HEAD/BODY value helper uses a backward delimiter search with slash and
backslash as its supplied set. When that helper reports a positive position,
the selected path keeps the following substring. After that conditional step,
it maps ASCII uppercase letters to lowercase. The search consults a selected
byte-classification helper, whose selected branches are traced below. This reading establishes the shown trim branch
and ASCII case transformation, not universal basename, multibyte or
Unicode behavior. PARAM/ATTR values are copied directly at their selected stores;
the HEAD/BODY transformation must not be attributed to them. **[bin]**

### Selected delimiter byte-classification boundary

The backward slash/backslash search calls its classifier with the stored string
and a one-based candidate position. A zero global gate returns zero directly;
otherwise the wrapper passes the corresponding zero-based position to a helper.
On the selected ordinary nonnegative-index path, null string data or a zero byte
at that position yields zero. At position zero, shared-bitset membership of the
current byte selects one or zero. At a later position, an odd-length consecutive
run of bitset-member bytes immediately before it yields two; otherwise current-byte
membership selects one or zero. These are byte classifications, not recovered
encoding labels. **[bin]** Evidence: `DEV-ANIMATION-FRAMES-20261129`.

After a delimiter match, the caller accepts that position for classifier results
zero or one. Result two instead skips the candidate and the preceding position
before continuing backward. This connects the selected classifier to the returned
split position; it does not identify the global gate or bitset initialization,
establish a Unicode or multibyte contract, enumerate other callers, or demonstrate
any filename lookup or runtime outcome. **[bin]**

### Selected frame-reader construction

The selected `ANI` branch enters frame-reading state. Accepted nonempty
placement rows are collected using a local requirement of four rows, or one
after the previously traced `SINGLEDIRECTION` branch. Before attaching another
accepted row to an already full current frame, the reader appends that frame
and starts another. Empty or rejected rows are not established as direction
slots. At `ANIEND`, a current frame with enough rows is finalized and appended;
one with too few rows is discarded. The selected EOF cleanup does not append
an incomplete pending frame. These are stored-row rules, not a runtime direction
or whole-file acceptance contract. **[bin]**
Evidence: `DEV-ANIMATION-FRAMES-20261129`.

Each comma-separated placement segment must tokenize to exactly three tokens.
A numeric first token selects the first sprite record with a matching stored
identifier. Alternatively, a `PARAM` or `ATTR` prefix selects a converted numeric
suffix. Admission requires either a matching sprite or a selector of at least
one. These placement branches have no local eight/five upper bound: the bounds
on default-header stores above belong to a different operation. The other two
tokens are converted to stored integers; their graphics units and full domain
remain open. Reference conversion has a local exception edge distinct from the
following coordinate conversions, so no uniform malformed-record recovery rule
is claimed. **[bin]**

While a current frame exists, lines whose trimmed text starts with `WAIT` or
`PLAYSOUND` are appended to its text with a newline; this recognition is a prefix
test. No arguments are interpreted at that carry point. The selected finalizer
resets an integer count to one, then converts and adds only the first argument
from each WAIT-prefix line having at least two tokens. That is an additive stored
count, not measured timing. `ANIEND` calls this finalizer directly; the earlier full-frame
append branch has no direct call to it. Finalization of every frame is therefore
not established by these selected call sites. **[bin]**

For a PLAYSOUND-prefix line with an argument, the finalizer passes the first
argument through a text helper. A nonempty result becomes a sound record carrying
the current count. With enough arguments it attempts two floating conversions;
the selected short-argument and exception branches store the pair 1.5 and 2.0.
The shared file-input helper is traced below; its returned candidate is not an
audio result. The selected floating-conversion boundary is traced below; field
units and downstream audio execution remain unbound. This is frame-data construction, without a playback,
numeric-domain or disk-output guarantee. **[bin]**

### Selected floating-conversion boundary

The optional PLAYSOUND pair uses the same checked conversion wrapper twice.
The wrapper supplies a ten-byte local result slot to a parse routine in its
selected floating mode, then tests the returned status byte. A nonzero status
loads that result as an x87 floating value; the caller stores each result in an
eight-byte field. A zero status takes the previously bound shared error-dispatch
path, rather than assigning an explicit numeric default in this wrapper.
**[bin]** Evidence: `DEV-ANIMATION-FRAMES-20261129`.

The selected parse routine saves its x87 control word, clears floating exceptions,
and takes sign, digit-accumulation, global-byte decimal-marker and exponent
branches. After its trailing-literal-space helper it requires a NUL byte; its
selected floating store is followed by a floating-status test before success.
It restores the saved control word, which is not a claim to restore all prior
floating-point status. The decimal-marker byte's initialization/current value
and the external arithmetic-scaling helper remain untraced. These branches do
not establish a complete strict grammar, mandatory-digit rule, locale policy,
nonfinite acceptance or overflow outcome. **[bin]**

Both pair conversions lie in the selected caller's exception region. The
short-argument branch and the shown handler assign both values, 1.5 and 2.0,
before continuing to the normal sound-record append. Those are caller defaults,
not a parser-local zero/default conversion. Full runtime exception matching,
field units, precision/range behavior through the later stores, audio success
and playback remain unproved. No editor or conversion experiment was run for
this follow-up. **[bin]**
### Shared file-input candidate paths

The selected GANI reader and PLAYSOUND finalizer call a shared helper that clears
its output, applies the previously traced name helper and stops on an empty
result. Its first predicate uses `FindFirstFileA`, rejects a directory attribute
and forms a file-date result. It calls `FileTimeToLocalFileTime` without testing
that return, then tests the return of `FileTimeToDosDateTime`; the outer predicate
compares the resulting value with minus one. This is not an unconditional
file-presence test. A positive direct branch attempts `GetFullPathNameA` with a
260-byte buffer and uses its returned length. Successful expansion and arbitrary
path-length behavior are not established. **[bin]**
Evidence: `DEV-EDITOR-FILE-INPUT-20261130`.

Otherwise the helper looks up the normalized name in one list and uses the
resulting index in a paired path list. A stored path must pass the same predicate;
failure deletes that index from both lists and retries lookup. A miss searches
one stored root, then a root obtained through an untraced helper. Nonempty search
results are added to both lists using the name helper's result as key and the
returned candidate as value. Cache initialization, synchronization and root
meanings remain open. **[bin]**

The selected search helper first tests root plus requested name. Otherwise it
enumerates `*.*` with `FindFirstFileA`/`FindNextFileA`, recurses only into directory
entries other than `.` and `..`, and returns the first nonempty recursive result.
Its selected paths close the enumeration handle through `FindClose`. This binds
the shown recursion, not an actual searched tree, stable ordering, cycle handling
or complete traversal. Returned cache/search strings are not proved universally
canonical or absolute. **[bin]**

The GANI caller has distinct input branches. A nonempty global string supplies
an alternate load-name candidate; its origin is not bound. Otherwise the caller
keeps the original request as a candidate and tests that candidate for a literal
dot. Only the dot-absent branch appends `.gani` to the trimmed/lowercased request
and passes it through shared lookup. A dot-present request bypasses that lookup.
The paths join the same stream-loading operation; no inline-content input interface follows
from the global branch. Selected stream construction and buffer-read wrappers
do not establish actual open/read results, encoding or error recovery. **[bin]**

The PLAYSOUND finalizer passes its first argument to the same shared helper and
adds no extension at that call site. A nonempty returned candidate becomes the
sound record's stored string. That is filename-candidate acquisition, not audio
execution or format support. No editor execution or filesystem-search experiment
was performed. Global state, multibyte name boundaries, fallback-root derivation,
file-open/read behavior, full grammar and runtime remain open. **[bin]**

### Selected line-list output dispatch

A later exact-input static read binds the writer's previously untraced virtual output operation through its recorded class table. The selected list-construction path initializes the object's class pointer; the recorded table links the output operation to a file-stream wrapper and its stream/text methods. These are recorded static bindings, not a guarantee about every possible runtime class or mutable global state. **[bin]** Evidence: `DEV-EDITOR-OUTPUT-DISPATCH-20261201`.

The selected text accessor obtains a count and indexed strings through its list interface. It computes a requested string length by adding each item length plus two, then visits those items again. For each nonempty item span it calls a copy helper; after each item, including an empty or final one, it writes literal CR then LF bytes. This binds the shown CRLF assembly, not the complete copy/allocation primitives, encoding, embedded-NUL policy, arithmetic domain or byte-for-byte native output. **[bin]**

The recorded output target forwards the filename into a file-stream constructor with its create-mode value. That selected branch calls imported `CreateFileA` with `CREATE_ALWAYS`: the documented operation requests creation or truncation of an existing writable file. This is an API request, not an observed filesystem result. A negative returned handle takes the shown error-construction/dispatch path. See [Microsoft's CreateFileA contract](https://learn.microsoft.com/en-us/windows/win32/api/fileapi/nf-fileapi-createfilea). **[bin][doc]**

The next selected method obtains the assembled text and its stored length. For a nonzero count, the counted-write wrapper reaches imported `WriteFile` through the recorded stream method. The file wrapper maps API failure to a sentinel and the stream adapter maps that to zero; the outer wrapper compares the resulting count with the requested count and takes an error-construction/dispatch path on mismatch. A zero count skips that write call, not the earlier stream construction. The selected argument and result roles agree with [Microsoft's WriteFile contract](https://learn.microsoft.com/en-us/windows/win32/api/fileapi/nf-fileapi-writefile). **[bin][doc]**

No editor or filesystem experiment was run. Full virtual-method/global-state coverage, primitive semantics, stream destruction, exception recovery, successful or durable output, native round trips and playback remain open. Stored text can still contribute arbitrary lines; this does not promote the earlier absence of a dedicated signature-submission branch into a universal saved-file claim. G340 remains partial. **[inf]**
## Limits and implementation use

- [x] Trace the selected Generate World action to the colour classifier and
  serializer branch; [static path](#selected-static-generation-path).
- [x] ~~Trace the selected red-tree mask, neighbor conditions and stamp tile mapping.~~ [Static mapping](#selected-red-tree-mask-and-stamp-mapping).
- [ ] Establish native red-tree output and rendered appearance separately.
- [x] ~~Bind the selected existing-file initializer branch to the reader's header selection.~~ [Selected boundary](#selected-existing-level-reader-boundary).
- [x] ~~Bind selected text-board header, row construction and two-character lookup.~~ [Text-board construction](#selected-text-board-construction).
- [ ] Establish name preservation through loading and generation, dynamic stream
  effects, merge correctness and successful MNG decoding before claiming them.
- [x] Trace the selected exact-editor flag reader and conditional writer;
  [bounded result](#selected-animation-flag-read-and-write-paths).
- [x] ~~Bind selected exact-editor sprite fields, default-slot emission and frame placement serialization.~~ [Bounded writer contract](#selected-sprite-default-and-frame-serialization).
- [x] ~~Trace the selected SPRITE declaration's required fields and numeric error edge.~~ [Reader boundary](#selected-sprite-declaration-reader).
- [x] ~~Bind the selected default-header reader guards, missing-value behavior and HEAD/BODY transformation.~~ [Reader paths](#selected-default-header-readers).
- [x] ~~Trace selected frame grouping, placement admission and frame-text finalization.~~ [Reader construction](#selected-frame-reader-construction).
- [x] ~~Bind the shared file-input candidate helper and its selected GANI/PLAYSOUND callers.~~ [Candidate paths](#shared-file-input-candidate-paths).
- [x] ~~Trace selected explicit signature construction and the selected resource-result gate.~~ [Selected boundaries](#selected-signature-and-resource-result-boundary).
- [x] ~~Bind that result local to the selected normal return continuation.~~ [Retained tail](#selected-signature-and-resource-result-boundary); cleanup completion, exceptions and runtime remain open.
- [x] ~~Bind the selected floating-conversion status boundary and caller pair defaults.~~ [Conversion boundary](#selected-floating-conversion-boundary).
- [x] ~~Bind the selected recorded-class line-list output and text/stream wrappers.~~ [CRLF and I/O request paths](#selected-line-list-output-dispatch); successful/durable output and runtime remain open.
- [ ] Establish the wider exact-build animation/movie grammar, tokenization,
  errors, output effects and runtime behavior; no later-editor grammar is transferred.

The package identity is useful when choosing version-specific evidence. The
generator help and interface are candidates for the image-to-world tool contract,
with the source grades above. They do not justify changing an existing generator
implementation or client wire profile without the missing behavior evidence.
