# Four stored GS1 signatures in Windows 2.05 rev 2

## Scope and provenance

`[bin]` The exact Windows x86 executable is identified by researcher-supplied MD5 `f3fdf54d943fa91c89acba5bb695db99` and SHA-256 `b0e39a04ca0891d0f02282a113a1cd80ddf7a1880a786c5831f26a452e8cbb08`. These findings apply to this 2.05 rev 2 input only.

The editor reviewed the sanitized handoff for evidence ID `GRAAL-E201-20261109-01`, registered in [the evidence index](../docs/evidence-index.tsv). Artifact and private-record hashes and static observations are researcher-supplied; the editor did not inspect the executable or underlying raw proof.

## Stored letters

`[bin]` The bounded static record search found one matching record for each command, with a reference to its terminated signature. The stored argument-letter sequences are:

| Command | Stored signature |
| --- | --- |
| `toinventory` | `S` |
| `puthorse` | `MRR` |
| `showimg` | `RMRR` |
| `replaceani` | `MM` |

`[bin]` These agree with the literal-letter entries in [the earlier GS1 reference](gs1-reference-205.md#commands-161-205). The alternative letters formerly printed in [the command reference](gs1-command-reference-205.md#commands) do not describe these four stored sequences and are corrected there.

## Checks and limits

`[bin]` The researcher extracted the original ZIP, hashed the executable, checked command-name references against the static record layout, and checked the referenced signatures and their terminators. No runtime code was executed.

- [x] ~~Resolve which literal letters the four records store.~~ The table above records the bounded static result.
- [x] ~~Determine whether differing argument descriptions in the older notes express equivalent runtime behavior.~~ The later bounded command labs show that a shared letter does not imply identical conversion; see the follow-up below. Complete grammar and all-command equivalence remain open.
- [x] ~~Check argument conversion and coercion at runtime.~~ The four selected commands have existing lab results; this is not coverage of every command or input.

The original correction changed literal signatures only. Later [command labs](../protocol/lab-appe-hostb-2026-11-20c.md#gs1-argument-conversion-on-205-e201) and [the follow-up scenes](../protocol/lab-appe-hostb-2026-11-20d.md#replaceani-and-showimg-on-205-e201) settle the four-command runtime subset carried in [manual section 8.2.1](../manual/08-scripting/02-gs1-reference.md#821-argument-signature-letters). In particular, message-code expansion differs between commands carrying the same letter. Those are prior lab findings, not results of the static reading below.

## Selected compiler distinction

`[2.05][bin]` A separate static reading of the same exact retained 2.05 rev 2 input follows the command-table signature into the compiler's argument dispatch and statement construction. Selected instruction, table and literal records are associated with `GS1-SIGNATURE-PARSER-205R2-20261129` in [the evidence index](../docs/evidence-index.tsv). The input was freshly identity-checked before reading; no client or script was executed.

`[bin]` The selected dispatch sends `M` and `S` to the same string-storage branch. When the statement-building context is present, that branch copies argument text into the statement's string fields and appends it to the statement text. `R` takes a separate helper/result-storage path and appends text from the returned object. These are construction paths, not a recovered numeric grammar, coercion rule or argument-count limit. The usage builder labels both `M` and `S` as string and `R` as real.

`[bin]` Before that shared storage branch, the compiler distinguishes `S` from `M`. With one signature letter remaining, when the selected separator-search helper reports another comma, the compiler takes its diagnostic/failure path unless that letter is `S`. For `S`, it retains the remaining argument text. Thus shared storage and a shared usage label do not make the complete selected parser paths interchangeable.

`[bin]` The separator helper delegates grouped-text handling to another routine. Its complete quote, escape and nesting rules, normalization helpers and expression-construction callees are not recovered here. The finding is conditional on the selected helper's reported separator; it is not a rule for every spelling containing a comma. Executor expansion, complete runtime coercion, other builds and general equivalence remain separate from this finite compiler distinction.
