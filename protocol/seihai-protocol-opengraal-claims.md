# Seihai protocol notes: OpenGraal-derived claims

Date: 2026-12-03. Tags: **[doc]** Seihai protocol overview attribution · **[inf]** open confirmation.

## Why this note exists

The Seihai client protocol overview (`documentation/protocol.md` in `squirelworks/seihai`) says it derives partly from public sources, naming OpenGraal connection code alongside GServer-v2 and cleaned observations of client 2.05 rev 2. Packet ids and wire formats are facts and may be used, but each claim that rests on OpenGraal connection code still needs confirmation from our own notes, captures or static reads before it counts as settled analysis in this repository.

## Selected display/state comparison (2026-12-04)

The [Seihai overview at revision 2327c627](https://github.com/squirelworks/seihai/blob/2327c627a1aaec03f589abcb2c289da070921ff9/documentation/protocol.md#L3)
gives a mixed document-level attribution. It does not identify an OpenGraal
origin for each claim. The following selected comparison inventories independent
published support; it does not reconstruct that original attribution. **[doc]**

| Overview claim | Independent published support and limit |
| --- | --- |
| STARTMESSAGE is trimmed RTF/HTML text | The [layout table](../version-profiles/plo-layouts-217-231.tsv) row 41 describes trimming and RTF/HTML handling for the selected 2.17.1, 2.22 and 2.31 clients; it does not independently establish every meaning attached to a welcome page. |
| STAFFGUILDS is a comma list | Row 47 records comma-text storage. The [dispatcher description](../client-internals/decomp-findings-2026-10-24-b/02-server-to-client-layouts.md#dispatcher-shape-all-builds) separately describes quoted comma text. |
| BIGMAP/MINIMAP have four comma fields, with floating-point x/y | Rows 171/172 record the four-field admission and two floating-point parses for those selected builds. |
| A positive GHOSTICON flag shows the icon | Row 174 records that positive-flag condition; the overview's separate server-observation details are not established by this table. |
| RPGWINDOW is a quoted welcome/credits list | Row 179 establishes raw text passed to the window, not the claimed welcome/credits field semantics. That portion remains unconfirmed by this comparison. |
| STATUSLIST is a list of status names | Row 180 establishes raw text passed to the existing form, not the claimed list grammar or name semantics. That portion remains unconfirmed by this comparison. |

These are existing published static-reading claims, not fresh client execution
or newly checked native artifacts. They do not transfer the selected-build
results to every profile in the overview. **[doc]**

### Correct source locator

The overview's [layout-source paragraph](https://github.com/squirelworks/seihai/blob/2327c627a1aaec03f589abcb2c289da070921ff9/documentation/protocol.md#L97)
refers to `plo_layouts.tsv` under the decomp-findings directory. That file is not
present there at the compared Analysis revision. The directory's
[own introduction](../client-internals/decomp-findings-2026-10-24-b/02-server-to-client-layouts.md)
explicitly names the actual [layout table](../version-profiles/plo-layouts-217-231.tsv).
This corrects the locator for readers here; changing Seihai's overview remains a
separate owner-side documentation follow-up. **[doc]**

## Open

- [ ] Inventory the OpenGraal-attributed claims in that overview and confirm or replace each from Graal_analysis evidence. → App. E#622
