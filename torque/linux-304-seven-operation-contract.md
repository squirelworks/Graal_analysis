# Seven-operation contract in the Linux 3.04 Torque executor

## Exact input and evidence boundary

[bin] This is an offline static contract for the archive-labelled Linux 3.04 fixed x86 analysis executable, SHA-256 `6e9e35a3ef1320e9705db382ea3184cec07cfce5cac9fb2a550d79fe41931e86`. That analysis ELF is an unpacked derivative of the original packed executable, SHA-256 `7901897411ffcee7b72806d5d021d0b42f5670739ad2ed97467fc86bc75690d0`. The two hashes identify different artifacts. This note does not transfer the static contract to another platform or authenticate a release label beyond the owner collection.

[bin] The original seven-operation publication used the sanitized owner consultation listed under Evidence lineage. Its private native review covers seven selected operations. That editor could match the document's digest; those underlying native observations remain researcher-supplied. The later returned-storage follow-up below identifies its additional selected retained-source reading separately. No raw native text, addresses, original script or asset bytes are published here.

## Operations and their limits

[bin] Immediate load, selector 65, consumes its following operand word and pushes that word's exact 32-bit payload. Discard, selector 64, consumes one integer stack entry. Preserving the immediate's bits is separate from interpreting those bits when formatting a number.

[bin] Conditional selectors 7 and 9 consume their condition. Selector 7 takes its branch when the condition is zero; selector 9 takes its branch for any nonzero payload. A taken branch sets the next position to an absolute index in the code-word array. That target is neither a relative distance nor a byte position. Selector 12 is an unconditional absolute jump and does not consume an integer stack entry.

[bin] Integer-to-string selector 63 formats the 32-bit payload as a signed decimal value, then consumes it. Consequently the payloads 2147483648 and 4294967295 format as `-2147483648` and `-1`, respectively. Loading those values need not change the stored bit pattern.

[bin] Return, selector 13, exits through cleanup and returns the current string position. It does not implicitly convert or pop an integer. Explicit conversion followed by return is supported by this path. Plain return does not establish an initially empty string, a fresh invocation state or ownership of the returned storage.

## Selected returned-storage and caller boundary

[bin] A later bounded review read the retained exact-input executor source and selected caller records in place. The executor source and assembly records match the native entries in the earlier source index; their retained provider subject identifies the same analysis ELF above. This is retained-source identity, not a fresh original-executable availability check or runtime observation. Evidence: `LNX304-RETURN-STORAGE-20261201`.

[bin] After its selected cleanup call returns, the executor loads a shared string-storage base and current position, adds them and returns that address. No separate result allocation or byte-copy call appears between that cleanup return and the executor's return. The cleanup helper and complete allocation graph are not covered by this observation; this is not a promise that an invocation never allocates or copies.

[bin] In the same retained executor decompile, selected string-state operations save, restore or advance one address component of that shared sum and write NUL relative to the same pair. This supplies a concrete mutable-storage context for the already-published current-string return. It does not establish a fresh empty result, an independently owned result string, exact pointer validity across later operations, or the point at which storage changes or becomes invalid.

[bin] One selected wrapper's normal branch assigns the executor result to its return variable and forwards it, without a separate string copy in that assignment/return window. Another selected caller invokes the executor without using its return value, then returns its own status. These are selected caller edges, not a complete invocation or registered-native-callback result contract. Initial state, cleanup effects, ownership, lifetime, reentry/thread behavior, exceptional paths and native execution remain open; G351 is partial.

## Independently authored expectations

[inf] The adjacent [conformance vectors](linux-304-seven-operation-vectors.json) contain seven independently authored word sequences. Three distinguish signed formatting, one tests discarding exactly one entry, two exercise taken conditional branches and condition consumption, and one exercises an unconditional absolute jump. These are static-derived acceptance expectations, not recordings of original-client execution. They are not native failure-handling or malformed-input specifications.

[bin] At the separately identified [reproduction snapshot](https://github.com/squirelworks/graal-client-repro/tree/25a3a19668ae112eef73a10ba1d0df2972e997b5/common/torque/console/vm), the inspected branch/stack behavior agreed with this subset, while unsigned integer formatting disagreed for high-bit-set payloads. This comparison concerns that snapshot; it does not assert the present implementation still has the mismatch. Its validation, execution budgets, errors, initial state and instruction-count conventions are implementation policies, not demonstrated original-client behavior.

## Relationship to earlier Linux work

[cap] The earlier [startup and reader note](../client-internals/linux-304-startup-reader.md) established a successful original-client compiled read. A later bounded observation links reading to first-handler entry, but does not supply completion results for these seven test sequences. Neither observation is an oracle for a whole Torque VM. The [packaged-stream round trips](../formats/linux-torque-resource-scope.md) establish serialization identity, not semantic equivalence of execution.

[bin] Before this consultation, formatting, stack consumption and return details in the implementation slice were provisional. The researcher inspected retained native evidence offline and reported the bounded contract above. No client, debugger or server was launched to prepare this publication. Server and server commit: none. This work does not settle Windows-specific Appendix E#503.

- [x] ~~Record the selected static operation contract and independent vectors.~~
- [ ] Execute independently authored vectors on the exact original input with qualified result observations.
- [ ] Determine initial invocation state, exact string lifetime/invalidation and exceptional-input behavior separately; the [selected returned-storage/caller boundary](#selected-returned-storage-and-caller-boundary) does not settle them.

## Native-call evidence beyond the seven operations

[bin] The separately retained static execution-chain review identifies function/namespace lookup, an object-call branch, recursive executor entry for script-defined functions, and dispatch through registered native callbacks with argument-count checks. It also reports a path that rewrites a resolved-call word or operand into a cached form. These are selected static paths in the exact analysis input identified above, not observed native callback invocations. Several namespace/registry helpers lie outside that selected export, so their internal policies remain unresolved.

[doc] The existing [registrar argument-count study](engine-304.md#argument-counts) supplies inclusive counts: the command name counts, methods also count the object as the second value, and maximum zero means no upper bound. Those published facts are not rediscovered here. They specify logical argument accounting, not the memory representation, allocation, lifetime or native calling convention of a callback's argument array. Maximum zero is not evidence of a C variadic calling convention. The older registrar note does not itself provide a full input digest; shared version labels alone do not independently authenticate its linkage to this review's exact bytes.

[inf] The seven-operation return result above belongs to the script executor. Returning the current string position does not establish a registered native callback's result type, conversion, storage ownership or lifetime. This review does not supply a complete argument/result adapter or a native builtin execution oracle.

[bin] Exact case handling, namespace inheritance/package precedence, duplicate registration, argument coercions, arity-failure behavior and cached-call invalidation remain unqualified by these selected paths. No retained behavioral contract for the builtin echo is established here. Implementations may choose explicit API policies for those unknowns, but passing policy tests is not evidence of original-client fidelity. Later Graal-variable or event-name rules must not be transferred into this older console registry.

The added source key `LNX304-NATIVE-CALL-REVIEW-DOC` identifies the actual retained review document in [the source index](../docs/evidence-index.tsv). Its document digest is checked during publication preparation; the underlying native findings remain researcher-supplied. No decompiled function or assembly was newly inspected, and no client, debugger, provider or build was started for this document review. The earlier first-handler observation is not a native-call argument/result oracle.

- [x] ~~Separate the selected static native-call paths from complete argument/result fidelity.~~
- [ ] Obtain a separately qualified retained contract before asserting callback representation/results, registry policy or builtin behavior.

## Selected callback argument and pointer-result handling

[bin] A separate direct retained-source follow-up reads the executor's selected call packing and indirect-call instructions. On that packing path, at most twenty stored argument offsets are selected. The first pointer slot receives the command pointer; each following selected slot receives the shared string-storage base plus its stored frame offset. The accompanying count is the selected-entry count plus one. This is a local packing bound, not a universal command-arity limit, argument-coercion rule or string-lifetime guarantee.

[bin] One selected indirect-call instruction sequence pushes the argument-array address, that count and the current context value before calling through the resolved entry. The selected continuation interprets the returned machine word as a pointer. This states the observed call boundary, not a complete callback ABI, a recovered context class, a freshly bound dispatch-table kind number or the behavior of every registered callback.

[bin] If the returned pointer equals the current string base plus position, the immediate branch updates the tracked result length from a helper result and bypasses the other-pointer transfer call. A null result instead clears the tracked length and writes a zero byte at the current destination. For another nonnull pointer, the selected path obtains a reported length, compares the required span with tracked capacity, may call a buffer helper and update the base, then passes the returned pointer and current destination to another helper. Those helper implementations are not independently bound here; no particular library API, successful allocation/copy, termination, ownership or later invalidation contract is asserted.

[doc] Evidence `LNX304-CALLBACK-ADAPTER-20261202` identifies this selected retained-record review in the [evidence index](../docs/evidence-index.tsv). The original executor and instruction-record digests were matched to the existing source index, and their recorded subject agrees with the analysis identity above. Unlike the earlier document-only native-call summary, this follow-up reads selected source and instructions in place. It acquires no new executable and runs no client, callback, script, debugger, provider or server. Argument encoding, dispatch-table binding, complete result-conversion behavior, registry policy, helper behavior, storage lifetime and runtime remain open; G352 is partial.

## Selected scalar and low-byte result continuations

[bin] A separate read of the same retained executor records follows the remaining selected indirect-call continuations. The following code words 56, 57 and 58 select integer-stack, floating-stack and discard handling at these call sites; the shown branches consume that following word. This does not freshly bind the native-entry dispatch-table kind numbers or prescribe a universal callback ABI.

| Selected returned representation | Following word 56 | Following word 57 | Following word 58 |
|---|---|---|---|
| 32-bit register word | Store that word in the integer stack. | Interpret it as a signed 32-bit integer and store the resulting double. | Discard the result. |
| x87 floating result | On the shown normal path, temporarily select truncation control, convert to a 64-bit integer, restore the saved control word, then store only the low 32 bits in the integer stack. | Store a double in the floating stack. | Pop the floating result without adding a numeric stack entry. |
| Low-byte result | Zero-extend the byte into the integer stack. | Zero-extend the byte before converting it to the stored double. | Discard the result. |

[bin] The byte-consuming branches preserve byte magnitude; they do not themselves normalize every nonzero value to one. An eight-bit representation permits 0–255, but this is not evidence that a callback actually returns every such value or that its declared type is Boolean. The selected return-unused call path does not retain a numeric result: it checks for following word 58, routes other consumers through a separate helper sequence, then joins string-result bookkeeping. No universal empty-string or default-result rule is established.

[bin] These are selected physical conversions and stores. The x87 branch does not supply a complete numerical-domain, exception or cross-platform rounding contract. Formatting/helper implementations, global state, type registration, other paths, ownership/lifetime and runtime results remain open. No callback or script was executed.

[doc] Evidence `LNX304-SCALAR-RESULTS-20261202` identifies the selected retained-source and instruction review in the [evidence index](../docs/evidence-index.tsv). The original executor/decode-record digests were checked against their existing exact-subject source index before this audit. This extends the earlier pointer-result tranche; it neither supplies a fresh executable identity check nor closes G352.

## Evidence lineage

The exact sanitized handoff digest and vector-document digest are registered in `docs/evidence-index.tsv` under `LNX304-SEVEN-OP-HANDOFF` and `LNX304-SEVEN-OP-VECTORS`. They identify owner-held editorial inputs, not invented raw evidence carriers. Exact executable identities are supplied by the sanitized input identity record under `LNX304-SEVEN-OP-IDENTITIES`.
