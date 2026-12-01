# Mac PowerPC gmap readers and 4.04r2 board dispatch

[bin] This note extends [the Windows 4.04r2 gmap heights note](gmap-heights-404r2.md)
to the native gmap readers in four Mac PowerPC executables. That note already
covers two things: the Windows 4.04r2 reader, and a Mac 4.04r2 tutorial gmap as a
file. What is new here is the Mac readers themselves and how they store the data.
This note does not find new `HEIGHTS` syntax and says nothing about rendering.

The source is a focused static review dated 2026-11-09. It covers:
- the shared v3 executable (archive labels 3.04 and 3.15r2);
- label 4.04r2;
- label 4.20r6;
- the shared v5 executable (five copies, one labelled 5.12).

Each reader was opened in its own build. No result was carried over from another build. No client was run.

## The reader in all four builds

**[bin] Command handling.**
- A `GRMAP001` check on the first line gates all command handling.
- The commands are handled in a fixed order: `WIDTH`, `HEIGHT`, `GENERATED`, `LEVELNAMES`, `GENSEED`, `LEVHEIGHT`, `LEVCHAOS`, `MINIMAPIMG`, `NOAUTOMAPPING`, `HEIGHTMAP`, `RANDOMSEEDS` and `HEIGHTS`.
- In 4.04r2, width and height are converted when the reader meets them. `GENERATED` regenerates width × height level names.

**[bin] `HEIGHTMAP`.**
- The block is read line by line until `HEIGHTMAPEND` or the end of the input.
- Rows 0 to height and columns 0 to width are stored as floats. Both bounds are inclusive.
- Rows are laid out with a stride of width + 1.

**[bin] Named `HEIGHTS`.**
- Only the first header argument is used. It is matched against the current level names. The other header arguments are not read in the opened branch.
- Up to nine rows of nine floats are stored in that level's entry.
- If the name is not found, nothing is stored, but the rest of the block is still read.
- A named block can also end at the end of the input.

**[bin] Other behaviour.**
- Unknown commands fall through.
- The opened body returns nothing, so it reports no parse status.

**[bin] 4.04r2 allocations.**
- The height branches allocate their buffers lazily, when a buffer is still empty and the dimensions are positive.
- The map grid holds (width + 1) × (height + 1) floats.
- The seed buffer holds width × height integers.

**[bin] v5.** v5 moved this setup into a helper that was not opened. The 4.04r2 allocation sizes and guards cannot be assumed for v5.

**[bin] `RANDOMSEEDS` boundary (v3, 4.04r2 and 4.20r6).**
- Columns stop below width, so that bound is exclusive.
- The row condition allows row = height, so that bound is inclusive.
- The buffer holds only width × height integers.

[inf] The row bound and the allocation do not match. The assembly comparison is now independently checked below; caller-enforced input limits and prior buffer state remain unresolved. It is not a confirmed defect or a safe-rejection policy.

**[bin] 4.20r6.** One input helper either moves a collection across or processes the input directly. Who owns the data afterwards was not traced.

### RANDOMSEEDS assembly follow-up

[bin] On 2026-11-21, the retained PowerPC assembly was read separately for shared v3,
4.04r2 and 4.20r6, using their registered static evidence listed below. In each,
the row guard skips rows only when they are greater than height, while the column
guard stops at width. The seed store uses row times width plus column, scaled to
four bytes. This independently corroborates the inclusive row and exclusive column
observations; it is not solely a decompiler comparison. The opened allocation
expressions reserve width times height integers.

[inf] That earlier assembly follow-up did not recover caller bodies or constructor/prior-buffer state. The later [selected 4.04r2 caller/input reading](#selected-404r2-caller-and-input-paths) adds finite call paths and direct constructor stores, while actual input limits, reused state, changed dimensions and runtime consequences remain unestablished. No client was run, and no malformed
input or safe-rejection behavior was tested. These results do not transfer to v5's
unopened setup helper.

### Selected 4.04r2 caller and input paths

[bin] A later execution-free instruction read follows one caller, the selected input lookup/materialization helpers and constructor field windows in the same exact 4.04r2-labelled PowerPC input. Fresh input identity and bounded instruction records are associated with `MAC-PPC-404-GMAP-CALLER-20261201`. This follow-up does not authenticate the archive label or extend these caller/state observations to the other three inputs.

[bin] The selected caller can choose a matching existing receiver or take a path that constructs a new receiver. Its common reader call passes that receiver and the address of a stored string member. It does not pass separate width, height or input-extent scalars in that selected argument setup. This is a call boundary, not proof that earlier helpers, constructors or other callers impose no constraints. The selected existing-receiver path does not newly invoke that constructor.

[bin] Selected late constructor instructions explicitly store one into each dimension field and null into the field later used for the seed-buffer pointer. The reader's separately inspected allocation sequence multiplies those dimension fields, scales by four and stores the allocation result into that same seed-pointer field. The later whole-receiver call is now traced in the [selected final-helper follow-up](#selected-constructor-final-helper), but its nested calls and other constructor callees prevent a guarantee of final post-return values or global alias invariance. These direct stores do not settle prior-buffer state on reused receivers or dimension changes during parsing.

[bin] At reader entry, a lookup searches a selected global collection using a string-comparison helper, returning a matching candidate or null on exhaustion. Comparison casing and path semantics remain unbound. With a nonnull candidate, nonnull contained source and positive source-length field, the reader resets the selected source-position field and calls a line-collection materializer. Otherwise it selects an alternate input adapter. The resulting collection's positive count and first-line comparison feed the already-described header gate.

[bin] The materializer clears the destination array/count, then repeatedly invokes the previously traced line helper, constructs retained line items and increments the destination count. Its selected exit tests an empty line result together with the source cursor at or beyond logical end minus one; it is not a per-map row-count gate. The alternate adapter also clears the destination, checks another helper's result, prepares a source object and calls that materializer. Filename/filesystem, encoding, ownership and complete input-extent contracts do not follow from these call instructions alone.

[inf] This narrows the selected caller/input and explicit initialization boundary; it does not settle the earlier RANDOMSEEDS row/allocation question. Complete constructor effects, physical source consistency, actual input limits, reused-buffer state, changed dimensions, other callers/builds and runtime consequences remain open. No client was executed and no malformed-input experiment was performed. G223 remains partial.

### Selected constructor-final helper

[bin] The same exact 4.04r2-labelled input's selected constructor makes a late call receiving the whole receiver. A later finite instruction read now covers that helper through its normal return, with fresh identity and mapped instruction records under `MAC-PPC-404-GMAP-FINAL-HELPER-20261201`. This is a selected state-association path, not a complete constructor or gmap validity contract.

[bin] Either a nonzero entry guard field or an already nonnull association field takes the immediate exit. Otherwise the routine iterates a selected global collection. A nonempty receiver string and nonnull candidate-side lookup object gate a lookup call. A signed-negative result continues the search. A nonnegative result stores the candidate association and derives a pair from the result: quotient by a candidate-side stride field, and remainder after subtracting quotient times that stride. Exhausting the search without an association clears the pair to zero. The lookup helper's full comparison/index contract and divisor domain are not established here; these are observed instruction branches and arithmetic, not a validation guarantee or physical coordinate/unit claim.

[bin] With an association, the pair is combined again as remainder plus quotient times the same stride to select a candidate-side collection slot. On the selected nonnull-slot path, the routine makes a conditional call on the receiver's prior stored pointer, stores the selected slot pointer into that receiver field, then calls another helper with the slot index and zero. Those calls alone do not establish destruction, ownership transfer or reference-count policy. Later field guards can call an unread postprocessor. A reverse iteration over another receiver-side collection copies the pair into each selected item's two fields and calls an item helper with the association.

[inf] No direct store to the previously identified dimension or seed-buffer fields appears in this selected helper body. Its nested calls, earlier constructor calls and possible aliases remain unreviewed, so this does not prove final dimension values, null seed storage, immutable initialization or safe reuse. Association/class identity, pair units, lookup semantics, downstream helper effects, changed-dimension policy and runtime remain open. No original client was executed. G223 remains partial.
### Selected 4.04r2 HEIGHTS record initialization

[bin] A later static read in the same exact 4.04r2-labelled input binds the initializer used on the selected named `HEIGHTS` path. Input identity, mapped instruction windows and the clear import binding are retained under `MAC-PPC-404-HEIGHTS-INIT-20261201`. This is a per-level sample record, separate from the whole-gmap constructor and its seed buffer.

[bin] After the existing name/index lookup, a nonnull record skips this initializer. The missing-record path allocates a new record, explicitly clears its source-link field and calls the initializer before the later numeric sample stores. A null source link, or a null backing pointer reached through it, takes a tail call to the imported `memset` with zero and a count of 324 bytes. That span is the same contiguous 81 four-byte sample cells later addressed as row times nine plus column. This establishes the selected fresh-record clear before supplied values are stored; it is not a reset on every named block, a short-file acceptance rule or a guarantee about final values after unread callees.

[bin] The initializer's other branch, with both source pointers nonnull, performs nine outer by nine inner single-precision loads and stores. In four-byte-element indices, outer `i` and inner `j` select source `8*i + 520*j` and destination `i + 9*j`, for `i,j` from zero through eight. This is a selected strided copy, not proof of a particular physical grid size, source extent, coordinate units or interpolation/rendering behavior. The selected new-record caller described above clears the source link and therefore does not take this copy branch; other callers and source-link setup remain unbound.

[inf] Complete numeric conversion, reused-record state, source lifetime/ownership, exceptional paths, final constructor effects, other builds and runtime behavior remain open. These observations do not settle the `RANDOMSEEDS` boundary, do not establish missing-cell defaults for the Windows input and do not transfer to v5's unopened setup helper. No client or authored input was executed. G223 remains partial.
## A v3 height writer

[bin] A second body in shared v3 writes height data. It does the following:
- builds a `weblevels` cache path;
- builds buffers that hold `GWEBL001` and, depending on a condition, `GR-V1.03` or `GR-V1.04`;
- for a level with active heights, writes `HEIGHTS`, nine comma-separated rows of nine samples, then `HEIGHTSEND`;
- below a threshold it writes a literal zero, otherwise it formats the number.

[inf] This is a candidate serializer, not a confirmed one. The exact layout, the threshold and the final write to disk are not established. The wrapper encoding and whether the output reads back correctly are also unknown.

## 4.04r2 board header dispatch

[bin] An opened 4.04r2 routine chooses how to load a board from the file header.

**How it chooses.**
- It returns early for null input or when a global gate is set.
- Otherwise it reads eight header bytes into a local buffer and compares that string.
- `GLEVNW01` goes to its own handler.
- Any other header takes a common path. That path passes a numeric argument of 12, or 13 for `GR-V1.02` and `GR-V1.03`.
- More helpers run for `GR-V1.00` through `GR-V1.03`, and one more is added for versions 1.01 through 1.03.

**What is not shown.**
- There is no `GR-V1.04` comparison in this routine.
- An unknown header that is not `GLEVNW01` also takes the common path.

[inf] So these comparisons are not a whitelist of accepted versions, and they do not show that 1.04 files are rejected. This dispatcher alone did not establish the meaning of 12 or 13. The selected downstream reading below now binds it to packed token extraction, not an unqualified literal tile-ID width.

## Selected packed board helper

[bin] A further execution-free reading of the same exact retained Mac 4.04r2-labelled input follows the common board helper, its byte reader and the selected text handler. Fresh identity, original byte ranges and PowerPC instruction records are associated with `MAC-PPC-404-BOARD-DECODE-20261129` in [the evidence index](../docs/evidence-index.tsv). This does not authenticate the archive's release label or transfer results to the other three Mac inputs.

[bin] The helper uses the supplied 12 or 13 to construct a low-bit token mask and a highest-token-bit control mask. It accumulates unsigned input bytes into a bit buffer, extracts a token from its low bits and consumes the supplied number of bits. The parameter therefore controls the packed **token width**. Because a token includes a control bit, it is not simply the width of every literal tile value.

[bin] A control token loads a repetition count from its low eight bits and can set a latched paired-value flag. The count-one path performs a single 16-bit store before the paired-state branch is considered. Other selected branches repeat one value or retain a first value and emit first/second pairs. Single-value paths stop at a count of 4096 entries; the pair path checks room for two. The helper tests completion against that output count. This is a finite normal-path reading, not a complete grammar for every control-token sequence.

[bin] The separate input helper copies bytes, advances its cursor and returns a byte count; it does not perform the bit extraction. Its copy is bound to the executable's `memcpy` import. The board helper does not inspect each returned byte count, and the dispatcher proceeds to later helpers without using the board helper's completion result as an immediate rejection gate. Thus these selected paths establish neither defined short-input behavior nor whole-file acceptance, destination allocation or rendering. No files were executed or malformed cases tested.

## Selected text BOARD record path

[bin] The selected text handler compares its header against `GLEVNW01` and `GSERVL01`. Its header and token helpers check equal string lengths and use the bound `strlen` and `memcmp` imports; the header helper returns the inverse Boolean of the token helper. This establishes the shown comparisons, not complete upstream input construction, normalization, case handling or file acceptance.

[bin] After removing a `BOARD` token, the selected branch requires at least five remaining fields. It converts the first four and retrieves the fifth as row text. In the ordinary BOARD field order, those results are x, y, width, target index and encoded row. The fourth result is used: it participates in a collection-size request and indexed lookup, and the selected path continues only with a nonnull target record. The full collection/allocation helper remains untraced; arbitrary layer compatibility is not established.

[bin] The selected row path compares x and y with 0 through 63, requires a positive width, compares x plus width with 64, and checks that the row text has at least twice the width. For each position it looks up two characters in a shared mapping object. Two nonnegative lookup results are combined as first shifted left six bits plus second, then stored as a 16-bit value at the target row position. The exact mapping alphabet and its initialization are not bound here, so this is not a fresh complete base64-alphabet or numeric-domain specification. Stores are incremental; no all-or-none row behavior is claimed.

[bin] The original function-size metadata did not cover the handler's normal loop exits. Additional selected instructions bind the shared normal return; trailing instructions belonging to the next function are excluded. Other record branches, exception effects, complete tokenizer context/numeric-domain semantics, accepted malformed input and successful loading remain outside this result. The packed helper and text BOARD path are separate from the gmap height storage and runtime questions above.

## Selected text BOARD integer helper

[bin] All four selected BOARD numeric fields call the same integer helper before
their previously described target/bounds checks. In the exact retained input,
the helper returns minus one for an empty stored string. Exact `true` and
`false` comparisons take early returns of one and zero respectively. These are
selected helper branches, not a claim that an entire BOARD record using those
spellings succeeds. Evidence: `MAC-PPC-404-BOARD-DECODE-20261129`.

[bin] Otherwise a literal lowercase `0x` prefix selects an extracted suffix
beginning after those two bytes. That suffix is passed to the bound `strtoul`
import with base sixteen and a null end-pointer argument. The other branch
passes the original text to the bound `atol` import. Mach-O indirect-symbol
metadata binds these import identities; they are not guessed conversion names.
No client or conversion-library implementation was executed for this reading.

[bin] A nonzero primitive result is kept. For a zero primitive result, exact
original text `0` or `0x0` keeps zero; the other shown paths replace it with
minus one. The early `false` result is separate from this filter. The selected
paths show no post-call end-pointer test or errno read. They therefore do not
supply a complete numeric grammar, full-consumption check, overflow policy or
general validation status. Tokenization, other text-record callers, library
behavior, runtime BOARD acceptance and rendering remain separate questions.
## Selected text token construction

[bin] Before keyword/BOARD dispatch, the selected text handler passes each
selected line object to a token-list builder. The builder creates an empty list,
trims its working string, then loops while that string is nonempty. It finds a
literal space byte (`0x20`), extracts the preceding substring as a token, appends
it to the list, removes that prefix and delimiter, and trims the new remainder.
When no delimiter is found, the selected substring reaches the string's end.
Evidence: `MAC-PPC-404-BOARD-DECODE-20261129`.

[bin] The initial/remainder trim predicate retains each byte's low seven bits
and compares them with `0x20`. It therefore removes boundary bytes `0x20` and
`0xA0`, not a general whitespace class. Interior splitting still looks for
literal `0x20` only. Extracted tokens are not separately trimmed: a `0xA0`
immediately before an internal space delimiter can remain on that token.
This is byte behavior, not a Unicode or encoding classification.

[bin] Initial and remainder trimming prevent edge/repeated literal spaces from
producing empty tokens in this selected loop. No quote-state grouping or
quote-unescaping step appears in it; the selected token constructor shares the
substring's string storage without a case conversion. This does not establish
upstream line preprocessing, arbitrary quoted-file syntax or complete casing
policy. Selected in-memory acquisition is traced [below](#selected-in-memory-header-and-line-acquisition); upstream source construction, encoding, embedded-NUL behavior, allocation/exception
paths, other tokenizers and runtime file acceptance remain open. The previously
bound integer helper is a separate stage and is unchanged by this result.

## Selected in-memory header and line acquisition

[bin] After the selected entry guards, the text handler resets its input object's
cursor and calls a line helper before comparing the header. On the matching
header path, it constructs the subsequent line list from that same input at its
advanced cursor. This binds the selected in-memory source sequence; it does not
establish how file bytes reached the object or validate its physical allocation.
Evidence: `MAC-PPC-404-BOARD-DECODE-20261129`.

[bin] Under the shown positive-length/backing-string guards, the line helper
scans from the cursor to literal LF or the declared logical end. If the selected
span is nonempty and ends with CR, it excludes exactly that final byte from the
requested copy. This applies at either chosen end, not only a CRLF pair; an
interior CR is not this scan's delimiter. It advances the cursor to one past the
scan position and clamps it to the logical end. The counted-copy helper's
positive-count branch is guarded at one million bytes and appends NUL/updates
length; the caller does not compare its copied length with the requested span.
This local guard is not a general file-size limit or complete-line guarantee.

[bin] The line-list builder repeatedly calls that helper. A nonempty result is
appended. An empty result is appended only when the post-read cursor is strictly
less than logical end minus one; otherwise the loop exits without that append.
It is therefore neither a universal empty-line filter nor a promise to preserve
every trailing blank. The handler then copies indexed list entries into the
already-described token builder. Source-object construction, cursor/allocation
consistency, fallback storage, charset/encoding, embedded-NUL behavior, exception
paths, complete EOF/file validity and runtime acceptance remain open. No reader execution or input experiment was performed.

## Limits

- Not established: source-object construction and other tokenization contexts, general case/quote policy, complete numeric-conversion behavior, constructor defaults and finalization.
- Not established: behaviour on malformed input, safety on hostile files, rendering, and whether a server accepts the data.
- The packaged tutorial gmap is documented in [the Windows note](gmap-heights-404r2.md#file-fixture). This note does not run any reader on it.

## Remaining work

- [ ] Positive control: an unchanged reader, reached naturally, returns successfully on a known-good map. Then vary only the height data in a one-cell map written for the test. Record storage and rendering separately.
- [x] ~~Check the `RANDOMSEEDS` row comparison against retained assembly in v3, 4.04r2 and 4.20r6.~~ [Assembly follow-up](#randomseeds-assembly-follow-up).
- [ ] The [selected 4.04r2 caller/input and direct constructor stores](#selected-404r2-caller-and-input-paths) are traced; the selected late helper adds association/pair propagation, while complete caller constraints, actual extent, constructor effects and reused prior-buffer state remain open for the assembly-confirmed `RANDOMSEEDS` boundary.
- [x] ~~Open the board helper that receives 12 or 13, and the `GLEVNW01` handler.~~ [Packed-token role](#selected-packed-board-helper) and [selected text BOARD stores](#selected-text-board-record-path); finite static paths only.
- [x] ~~Bind the selected BOARD integer helper's branches and immediate import calls.~~ [Finite helper reading](#selected-text-board-integer-helper).
- [x] ~~Bind the selected line-token builder and its boundary-trim predicate.~~ [Token construction](#selected-text-token-construction).
- [x] ~~Bind selected in-memory header/remainder line acquisition and its empty-result condition.~~ [Input acquisition](#selected-in-memory-header-and-line-acquisition).
- [ ] Establish the remaining text-record callees, mapping alphabet, complete numeric-domain/reader behavior and runtime acceptance separately.
- [x] ~~Bind the selected 4.04r2 per-level `HEIGHTS` initializer and its new-record call.~~ [Finite initialization and copy branches](#selected-404r2-heights-record-initialization); reused/final state and runtime remain open.

## Evidence

These are sanitized static summaries held by the researcher. They are registered in
[the evidence index](../docs/evidence-index.tsv). Raw exports and digests are
owner-held.

- `MAC-PPC-V3-GMAP-SCRIPT-20261109-R1`
- `MAC-PPC-404-GMAP-BOARD-20261109-R1`
- `MAC-PPC-404-BOARD-DECODE-20261129`
- `MAC-PPC-420-GMAP-SCRIPT-20261109-R1`
- `MAC-PPC-V5-GMAP-GANI-20261109-R1` (its gmap part; the animation part is in
  [the v5 animation-group note](../client-internals/macos-v5-animation-group-lifecycle.md))
