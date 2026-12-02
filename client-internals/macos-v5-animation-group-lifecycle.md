# Shared Mac v5 animation-group acceptance and cleanup

[bin] A focused static review on 2026-11-09 opened the GANI consumer in the
shared PowerPC v5 executable identity (exact digest owner-held)
`owner-held SHA-256 (not published)`.
Five archive copies share this executable, including one labelled 5.12;
the review does not authenticate those release labels. No native loader run
or animation playback was observed for this finding.

## Group acceptance and abandonment

[bin] Within ANI state, comma-delimited placement records are collected into a
group whose required count is four. SINGLEDIRECTION changes that count to one.
At ANIEND, the loader accepts a sufficiently populated group and discards an
incomplete one. End of input destroys a still-current group. Thus reaching
end of input is not evidence that an unterminated group was committed.

These are native construction/cleanup observations. They extend the general
directive inventory in [the GANI reference](../formats/gani.txt); they do
not establish full placement grammar or safe rejection of every malformed input.

## Stored duration and sound metadata

[bin] WAIT adds duration to an existing group. PLAYSOUND stores a resource
reference, the current duration and two default fields; both optional numeric
arguments must exist for those defaults to be replaced. Stored duration and
sound fields do not prove scheduling, units, audible playback or rendering.

[bin] SCRIPT collects source lines through SCRIPTEND or end of input and
returns text. The opened loader body does not execute an interpreter.
This is not evidence that GS1 or GS2 ran successfully.

## Selected endpoint-byte predicate

[bin] A further finite static read in the same shared-v5 input opens one helper used before selected GANI line comparisons. Fresh executable identity matches the earlier study, and the complete selected helper was mapped and read. This adds an endpoint-scan rule, not a complete preprocessing or grammar contract. Evidence: MAC-PPC-V5-ENDPOINTS-20261202.

[bin] The helper scans forward and backward using the same predicate: the examined byte's low seven bits must equal 32. For an in-range source byte, that matches exactly byte values 32 and 160. The forward position advances and the backward position retreats on a match. This is not a general whitespace-less-than-or-equal-to-space test or a lowercase conversion.

[bin] The helper then delegates using the original source and candidate positions: the first position minus one and the remaining backward position are passed onward. The delegated helper's extraction/count conventions and the fallback-state cell used outside the selected source range have not been bound here. The scan therefore does not by itself prove which string is returned or removed, including for empty input. Tokenization, quoting, comments, encoding, numeric conversion and runtime acceptance remain open; G132 stays partial. No original client or authored line was executed.

## Limits and decisive next test

- [ ] Observe one unchanged-loader positive control reach consumption and a
  successful return before testing incomplete groups with authored fixtures.
- [ ] Compare a complete one-direction group with one missing its terminator,
  keeping loader return, retained group state and rendering as separate results.
- [ ] Bind the extraction delegate beyond the [selected endpoint predicate](#selected-endpoint-byte-predicate), then trace tokenizer and numeric helpers before defining quoting, comments, exact numeric conversions or malformed-input compatibility.

The original placement grammar, actor tables, timing/playback consumers and v6
implementation remain outside this result. No reproduction implementation,
shipped animation source, asset or native code is included.

## Evidence

MAC-PPC-V5-GMAP-GANI-20261109-R1 is a sanitized researcher-held static summary;
its public evidence identifier is registered in [the evidence registry](../docs/evidence-index.tsv); the exact digest remains owner-held.
The original export remains owner-held. Other gmap observations in that source
are deliberately excluded from this animation scope.

- `MAC-PPC-V5-GMAP-GANI-20261109-R1`.
