# Public GS2 claim and evidence ledger

This is G207's first public-derived slice, dated 2026-11-29: eight selected Linux 6.03r7 x64 claims from already-published network-delivery and class-cache notes. It introduces no native observation, raw evidence record, executable identity attestation or new gap closure. The [JSON ledger](gs2-claim-ledger.json) complements the [evidence index](evidence-index.tsv), [manual source map](../manual/sources.tsv) and [existing notes navigator](../tools/navigator/README.md).

## Follow a claim

Each row has a stable claim ID, source-qualified input scope, source date, status, evidence scope, published source plus exact quote, existing public evidence IDs, manual location, open question and limits. Input scope is the published note's selected-build description; it is not a newly authenticated artifact or a new hash-based identity record. The linked source retains its identity and provenance qualifications. Sanitized-handoff IDs identify documents, not fresh raw captures.

The selected rows keep these distinctions:

- Descriptor length counts descriptor bytes; the body boundary adds the two prefix bytes. The superseded absolute-boundary interpretation points to its replacement rather than disappearing.
- Class-reader output is distinct from execution.
- The registered weapon's reader/executor identity and instruction sequence do not name its triggering event or turn native return 3 into script return 42.
- Continuation at position 2 does not establish an exact sleep interval or a complete snapshot contract.
- Stored-body CRC order and the later cache caller gates are static paths, separate from the network observations.
- Positive cache acceptance stays explicitly unknown in this source set; successful network execution does not fill that cell.

These are public-source classifications. They do not upgrade researcher-supplied native provenance or imply that every original carrier was independently re-read for this index. E202 and E207 retain the limitations in [the network note](../protocol/linux-603-network-gs2.md) and [the cache note](../formats/linux-6x-class-cache.md). Wider input, platform, lifecycle and fixture coverage remain open under G207.

## Check the references and authored vectors

From the repository root:

```
python tools/research-ledger/check_ledger.py
python -m unittest discover -s tools/research-ledger -p 'test_*.py' -v
```

The standard-library checker reuses the existing manual source-anchor helper (including code-block exclusion and duplicate headings) and verifies source/manual paths and supported anchors, exact quoted source text, evidence-ID resolution, required fields/dates/statuses, duplicate IDs and explicit supersession without cycles. It does not decide whether a behavioral claim is true. Valid structure is not independent native verification.

[Six authored vectors](../tools/research-ledger/descriptor-vectors.json) exercise one bounded arithmetic contract after the descriptor length has already been decoded. The first two bytes are opaque placeholders: no wire-integer encoding is specified or tested. Descriptor and body bytes are arbitrary authored examples, not copied client scripts or asserted valid GS2 programs. The nonempty example distinguishes body start H+2 from the old absolute-H interpretation; empty descriptor, exact end and truncated cases retain explicit outcomes.

The diagnostic helper rejects a short prefix, negative/noninteger length or a descriptor beyond the supplied payload. Those are this tool's strict rejection rules, not observed native malformed-input behavior. A malformed fixture's hex encoding is a test-data error, not an expected native or boundary rejection. The vectors neither run a client nor establish transport, parsing, execution, cache acceptance or scheduling.
