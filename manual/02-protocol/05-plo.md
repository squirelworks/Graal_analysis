<!-- manual: kind=reference status=draft -->
# 2.5 PLO message reference (server to client)

Field notation is in → §0.6, the message envelope in → §2.1.2, and the login reply sequences in → §2.3.6. The client-to-server messages that trigger many of these are in → §2.4, prop streams in → §2.6, and file downloads in → §2.7. Every id, with its wire byte, is indexed in → App. A.

> Status: draft. Layouts are given where a note measured or read them; ids with no layout in the notes say `unmeasured`. The staff tools' own server messages are in §7.

## 2.5.1 How a client reads a PLO

Before the per-message tables, the rules below say how a client treats any server-to-client message (PLO): short messages, unknown ids, and the two level pointers that decide where an NPC message lands [2.05] (protocol/packet-layouts.md#how-205-reads-a-message-205).

| Rule | Builds | Source |
| --- | --- | --- |
| Every handler checks a minimum length first and drops a short message silently | 2.05, 2.17.1, 2.22, 2.31 | [2.05] (protocol/packet-layouts.md#how-205-reads-a-message-205); [bin] (protocol/packet-layouts.md#server--client-ids-above-48-and-related-2171-222-231-bin) |
| An id with no case in the receive switch falls to one shared default arm and is ignored without error | 2.05 to 2.31 | [2.05] (protocol/packet-ids.md#server--client-plo_); [bin][srv] (protocol/client-versions.md#server--client-ids-handled) |
| 2.05 keeps two level pointers: the *named level*, set by every `PLO_LEVELNAME`, and the *object level*, which receives NPC messages (3, 150, 151, 166) and is set by `PLO_SETACTIVELEVEL`, or by each `PLO_LEVELNAME` when there is no NPC server | 2.05 | [2.05] (protocol/packet-layouts.md#how-205-reads-a-message-205) |
| Handlers for level objects (bombs, arrows, items, explosions, hits, trigger actions, horses, push-away) act only while the player stands in the named level | 2.05 | [2.05] (protocol/packet-layouts.md#how-205-reads-a-message-205) |
| A message the server re-emits for another player starts with `s player id`; with an unknown id, bombs, arrows, explosions and items are still shown without an owner, while fire spy, throw carried and player hits are dropped | 2.05 | [2.05] (protocol/packet-layouts.md#how-205-reads-a-message-205) |
| 2.17.1, 2.22 and 2.31 read "comma text" through the client's comma-text parser, which allows double quotes | 2.17.1, 2.22, 2.31 | [bin] (protocol/packet-layouts.md#server--client-ids-above-48-and-related-2171-222-231-bin) |
| The receive dispatcher takes the id as the first byte minus 32, checks it against a bound, and goes through an index table; the bound is id 185 in 2.17.1, 186 in 2.22 and 189 in 2.31 | 2.17.1, 2.22, 2.31 | [bin] (client-internals/decomp-findings-2026-10-24-b/02-server-to-client-layouts.md#dispatcher-shape-all-builds) |
| 4.20r6 and 4.20r8 take 100 and 108 before the main switch | 4.20r6, 4.20r8 | [bin] (protocol/v4x-clients.md#server--client-ids) |

Selected 1.25/1.27 normal receive branches describe administrator text at 35, an effect helper with bomb sound at 36, player-keyed incoming text at 37 and two converted components at 38. The early key is one decoded byte and its text tail may be empty; the effect branch's selected minimum is three payload bytes. These descriptive roles do not recover native enum names or establish later layouts, full consumers or runtime effects [bin] (client-internals/gserv-125-127-builds.md#selected-receive-handlers-35-to-38).

Selected 1.25/1.27 property readers have distinct own-player and sparse other-player case sets. NPC cases expand from 0–22 to 0–32, while both baddy readers have 0–10. The ten added NPC cases attempt gated indexed numeric storage at index `id - 23`; their `save[]` names, remaining value widths and runtime acceptance remain open [bin] (client-internals/gserv-125-127-builds.md#selected-property-decoder-case-sets).

For the same selected clients, raw NPC property 0 requests content using one adjusted length byte, while property 1 combines two adjusted bytes with a seven-bit shift. Their ordinary complete-field continuation requests skip `L + 2` and `L + 3` bytes including the property id; clamped slicing, differing downstream stores and unreviewed effects prevent a general acceptance or semantic-field claim [bin] (client-internals/gserv-125-127-builds.md#selected-npc-length-prefixed-fields).

A selected later consumer in both early clients adds message-38 components to a primary double pair through helpers that directly write those fields. Counter and helper-result gates bound the add/subtract path; auxiliary updates, activation, cadence and full-state restoration remain separate, unproved questions [bin] (client-internals/gserv-125-127-builds.md#selected-message-38-component-consumer).

## 2.5.2 Ids handled by build

For the six checked Windows x86 2.02/2.05 revisions, the corroborated entries mean distinct static receive routes, not successful runtime handling; payloads and effects require separate evidence [bin] (client-internals/receive-dispatch-revision-boundaries-2026-11-09.md#validation-and-limits).

Builds before 2.00 are in → App. C.2. *Bound* is the highest id the receive switch tests, written as in the source.

The separately identified early inputs with FileVersion 1.3.8.0 and 1.3.9.1 both have 45 selected static receive cases: 0–41, 43, 75 and 100, with unsigned bound 100. Matching case sets do not establish identical handler bodies, widths or runtime acceptance [bin] (client-internals/early-windows-callback-variants.md#selected-139-connection-and-receive-comparison).

| Build | Count | Ids handled | Source |
| --- | ---: | --- | --- |
| NewMain 24, 26 | 51 | 0–45, 75, 100, 150, 151, 153 (bound `0x99`) | [bin] (version-profiles/plo-handled-ids-by-build.tsv) |
| 2.00 (rev0–rev3) | 53 | 0–45, 75, 100, 150, 151, 153–155 (bound `0x9b`) | [bin] (version-profiles/plo-handled-ids-by-build.tsv) ; [bin] (client-internals/decomp-findings-2026-10-24-b/04-v2.00-client.md#server---client-ids-handled-200) ; [bin] (client-internals/decomp-findings-2026-10-24-c/plo_handled_ids_by_build.tsv) |
| 2.01 (+rev1) | 55 | 0–46, 75, 100, 150, 151, 153–156 | [bin] (version-profiles/plo-handled-ids-by-build.tsv) ; [bin] (client-internals/decomp-findings-2026-10-24-c/plo_handled_ids_by_build.tsv) |
| 2.02 (rev0–rev2) | 56 | 0–47, 75, 100, 150, 151, 153–156 | [bin] (version-profiles/plo-handled-ids-by-build.tsv) ; [bin] (client-internals/decomp-findings-2026-10-24-c/plo_handled_ids_by_build.tsv); [bin] (client-internals/receive-dispatch-revision-boundaries-2026-11-09.md#distinct-receive-routes) |
| 2.03 | 58 | 0–48, 75, 100, 150, 151, 153–156, 165 | [bin] (version-profiles/plo-handled-ids-by-build.tsv) ; [bin] (client-internals/decomp-findings-2026-10-24-c/plo_handled_ids_by_build.tsv) |
| 2.04 | 58 | 0–25, 27–48, 75, 100, 150, 151, 153–156, 165, 166 (26 dropped) | [bin] (version-profiles/plo-handled-ids-by-build.tsv) ; [bin] (client-internals/decomp-findings-2026-10-24-c/plo_handled_ids_by_build.tsv) |
| 2.05 (rev0–rev2) | 59 | 0–25, 27–48, 75, 100, 150, 151, 153–156, 165, 166, 168 (bound `0xa8`) | [bin] (version-profiles/plo-handled-ids-by-build.tsv); [2.05] (protocol/packet-ids.md#server--client-plo_) ; [bin] (client-internals/decomp-findings-2026-10-24-c/plo_handled_ids_by_build.tsv); [bin] (client-internals/receive-dispatch-revision-boundaries-2026-11-09.md#distinct-receive-routes) |
| 2.1 test 2, test 3 | 61 | the 2.05 set plus 49, 169 | [bin] (version-profiles/plo-handled-ids-by-build.tsv) ; [bin] (client-internals/decomp-findings-2026-10-24-c/plo_handled_ids_by_build.tsv) |
| NewWorld beta 1 | 53 | the 2.05 set without 2, 4, 17, 18, 154, 155 | [bin] (client-internals/decomp-findings-2026-10-24-c/08-test-builds-newworld-newmain.md#newworld-beta1--beta2) |
| NewWorld beta 2 | 55 | the beta 1 set plus 49, 169 | [bin] (client-internals/decomp-findings-2026-10-24-c/08-test-builds-newworld-newmain.md#newworld-beta1--beta2) |
| 2.17.1 | 79 | 0–25, 27–49, 68, 69, 75, 100, 150, 151, 153–156, 165, 166, 168–185 | [bin] (version-profiles/plo-handled-ids-by-build.tsv) |
| 2.22 | 80 | the 2.17.1 set plus 186 | [bin] (version-profiles/plo-handled-ids-by-build.tsv) |
| 2.31 | 81 | the 2.22 set without 44, plus 84 and 189 | [bin] (version-profiles/plo-handled-ids-by-build.tsv); [bin] (protocol/client-versions.md#server--client-ids-handled) |
| 3.04 (Linux) | 79 | 0–49, 68, 69, 75, 84, 100–102, 150, 151, 153–156, 165, 166, 168, 169, 171–176, 178–181, 184–186 | [bin] (protocol/v3x-clients.md#server--client-ids-handled) |
| 3.153 (Mac OS X) | 88 | the 3.04 set without 44, plus 67, 74, 82, 104, 131–134, 187, 189 | [bin] (protocol/v3x-clients.md#server--client-ids-handled) |
| public Windows 2.1.0.0 | 66 | 0–25, 27–49, 75, 100, 150, 151, 153–156, 165, 166, 168–174 (bound 174): the Graal 2002 ver10 set plus 2, 4, 17, 18, 154 and 155 | [bin] (protocol/v4x-windows-403r3-411.md#the-public-2100-for-comparison) |
| Windows 4.03r3, 4.04r2 | 98 | the same set in both; 100 is a case in the packet switch; 107 and 108 are not handled | [bin] (protocol/v4x-windows-403r3-411.md#server-messages-the-client-handles) |
| Windows 4.11 | 100 | the 4.04r2 set plus 107 (board change on a layer) and 108 (the probe answered with 162); 100 and 108 are tested before the switch, as in 4.20r8 | [bin] (protocol/v4x-windows-403r3-411.md#server-messages-the-client-handles) |
| 4.20r8 | 101 | 0–25, 27–43, 45–49, 67–69, 74, 75, 82, 84, 100–102, 104–108, 131–134, 150, 151, 153–156, 165, 166, 168–176, 178–187, 189–191, 193–196 | [bin] (protocol/v4x-clients.md#server--client-ids) |
| 4.20r8 against 4.11 | | adds 196; so 107 and 108 arrived between March and September 2006, 196 between September 2006 and January 2007; the four prop switches have the same case sets in 4.03r3, 4.04r2, 4.11 and 4.20r8 | [bin] (protocol/v4x-windows-403r3-411.md#server-messages-the-client-handles) |
| 4.04r2 (Mac) | 97 | the Mac 4.20r6 set without 107 and 108; one switch with bound 195, and 100 a case of it | [bin] (client-internals/mac-ppc-404-512/SUMMARY.md#plo-ids-handled-server--client) |
| 4.20r6 (Mac) | 99 | the 4.20r8 set without 41 and 196 | [bin] (protocol/v4x-clients.md#server--client-ids); [bin] (client-internals/mac-ppc-404-512/SUMMARY.md#plo-ids-handled-server--client) |
| 5.12 (Mac) | 101 | the Mac 4.20r6 set plus 140 and 197; against Windows 5.12 it lacks 41 | [bin] (client-internals/mac-ppc-404-512/SUMMARY.md#plo-ids-handled-server--client) |
| 5.00r7 | 102 | 0–25, 27–43, 45–49, 67–69, 74, 75, 82, 84, 100–102, 104–108, 131–134, 140, 150, 151, 153–156, 165, 166, 168–176, 178–187, 189–191, 193–195, 197 | [bin] (protocol/v5x-clients.md#server--client-ids-500r7) |
| 6.01r1 | 93 | the 6.03r7 set without 111 | [bin] (protocol/v6x-clients.md#server--client-ids-601-603) |
| 6.03r7 | 94 | 0–25, 27–40, 42, 43, 45–49, 67–69, 74, 82, 84, 100–102, 104–109, 111, 131, 134, 140, 150, 151, 153–156, 166, 168, 170, 172–174, 176, 178–180, 182, 183, 185–187, 189–191, 194, 195, 197, 198 | [bin] (protocol/v6x-clients.md#server--client-ids-601-603) |

The id table above shows which ids each build handles. The rules below explain its gaps and steps: ids nobody handles after a point, why one revision stands for its siblings, and what changed in particular builds [bin] (protocol/packet-ids.md#server--client-plo_).

| Rule | Builds | Source |
| --- | --- | --- |
| No build in the notes handles 26 (`PLO_NPCACTION`) after 2.03 (it is handled from 1.28 beta 2), or 152 and 167 | 2.04 to 6.03 | [bin] (protocol/packet-ids.md#server--client-plo_); [bin] (protocol/client-versions.md#server--client-ids-handled) |
| Revisions of one version share every handler shape (2.05 rev1 differs by one constant in 8), so any revision stands for the others; on the wire only 2.02 rev2 differs, by its token and id 37 | 2.00 to 2.05 | [bin] (client-internals/decomp-findings-2026-10-24-c/06-handler-changes-by-build.md#revisions-of-the-same-version) |
| 2.00 has no active-level reference, since 156 arrives in 2.01; level-addressed messages act on the current level | 2.00 | [bin] (client-internals/decomp-findings-2026-10-24-c/04-plo-server-to-client.md#active-level-gating) |
| 2.01 rewrites 0, 14 and 15 so the handler no longer waits for and then requests the level, the code side of map preloading; 154 and 155 go through a shared helper | 2.01 | [bin] (client-internals/decomp-findings-2026-10-24-c/06-handler-changes-by-build.md#200---201) |
| 0, 6 and 14 gain checks that skip reloading a level that is already loaded | 2.1 test 3 | [bin] (client-internals/decomp-findings-2026-10-24-c/06-handler-changes-by-build.md#21-test2---test3); [bin] (client-internals/decomp-findings-2026-10-24-c/08-test-builds-newworld-newmain.md#21-test2-and-test3) |
| Selected id 49 reads payload bytes 0/1 as `(byte−32)/2` into doubles, passes the tail at offset 5 to a string helper, and conditionally stores bytes 3/4 minus 32 as integers; byte 2 has no direct read in that branch. Helper transformations, later bounds, malformed input and runtime remain open | selected 2.1 test2/test3 inputs | [bin] (client-internals/decomp-findings-2026-10-24-c/08-test-builds-newworld-newmain.md#selected-test-build-id-49-field-reads) |
| NewMain 24 and 26 have one handler set between them, but differ from 2.00 more than any 2.0x revision does, so NewMain is a separate branch | NewMain | [bin] (client-internals/decomp-findings-2026-10-24-c/08-test-builds-newworld-newmain.md#newmain-24--26) |
| 2.31 drops 44 (`HASNPCSERVER`); the 2.3 release notes say Classic switched to the NPC server | 2.31 | [bin][doc] (protocol/client-versions.md#server--client-ids-handled) |
| 3.04 lacks 170, 177, 182 and 183, which 2.22 handles, and adds 84, 101 and 102 | 3.04 | [bin] (version-profiles/3.04-3.153.md#server--client-ids) |
| 4.20r8 drops nothing against 3.153 and adds 13 ids | 4.20r8 | [bin] (protocol/v4x-clients.md#server--client-ids) |
| 100 and 108 are tested before the packet switch, as in 4.11 and 4.20r8; earlier lists read from the switch alone left them out | 5.00r7, 5.12, 6.01r1, 6.03r7 | [bin] (protocol/v5x-clients.md#server--client-ids-500r7); [bin] (protocol/v6x-clients.md#server--client-ids-601-603) |
| Against 5.00r7, 6.x drops 41, 75, 132, 133, 165, 169, 171, 175, 181, 184 and 193 and adds 109, 111 and 198 | 6.01r1, 6.03r7 | [bin] (protocol/v6x-clients.md#server--client-ids-601-603) |
| A later client (5.07 and up, or 6.037, as the source note marks each id) ignores 26, 41, 44, 55, 56, 60, 78, 80, 81, 83, 132, 157, 159–164, 165, 167, 171, 175, 188 and 192 | 5.07, 6.037 | [srv] (protocol/packet-ids.md#server--client-plo_) |

**Settled question, formerly E#7: Receive-branch revision discrepancy, settled for the checked inputs.** Two tables placed ids 47 and 168 in different revisions; a static check settled it for the revisions read [bin] (client-internals/cross-version-timeline.md#server--client-packets).

| Part | Discussion | Source |
| --- | --- | --- |
| Claim A | The timeline formerly placed 47 at 2.02 rev 2 and 168 at 2.05 rev 1; those labels are corrected | [bin] (client-internals/cross-version-timeline.md#server--client-packets) |
| Claim B | The per-build table already had 47 in 2.02 revisions 0 and 1 and 168 in 2.05 revision 0 | [bin] (version-profiles/plo-handled-ids-by-build.tsv); [bin] (client-internals/decomp-findings-2026-10-24-c/04-plo-server-to-client.md#set-growth) |
| Settled | The exact-input check backs Claim B for Windows x86 2.02 revisions 0 to 2 and 2.05 revisions 0 to 2 (→ §2.5.2) | [bin] (client-internals/receive-dispatch-revision-boundaries-2026-11-09.md#distinct-receive-routes) |
| Scope | Route presence only; runtime handling, payloads and first occurrence across all branches are not established | [bin] (client-internals/receive-dispatch-revision-boundaries-2026-11-09.md#validation-and-limits) |

### 2.5.2.1 Graal 2002 static receive routes

These counts enumerate logical ids whose destination differs from the dispatcher's default, not accepted payloads or visible effects. The same counting method reproduces the previously published 2.05, 2.1 test 3, 2.17.1, 1.39 and 1.41 rev 1 rows. The bound is the highest logical id tested. [bin] (client-internals/graal2002-and-140-builds.md#the-builds)

| Input | Nondefault ids | Bound | Difference established by this study | Source |
| --- | ---: | ---: | --- | --- |
| ver7 | 55 | 169 | 2.1 test 3 set without 2, 4, 17, 18, 154, 155 | [bin] (client-internals/graal2002-and-140-builds.md#what-the-graal-2002-builds-settle) |
| ver8, ver9 | 56 | 170 | ver7 plus 170 | [bin] (client-internals/graal2002-and-140-builds.md#what-the-graal-2002-builds-settle) |
| ver10, ver13 | 60 | 174 | ver8/ver9 plus 171–174 | [bin] (client-internals/graal2002-and-140-builds.md#what-the-graal-2002-builds-settle) |
| v22 | 69 | 177 | restores 2, 4, 17, 18, 154, 155 and adds 175–177 | [bin] (client-internals/graal2002-and-140-builds.md#what-the-graal-2002-builds-settle) |
| 1.40, 1.40 rev 1, extra 1.41 rev 1 copies | 45 | 100 | 0–41, 43, 75, 100, as in 1.39 | [bin] (client-internals/graal2002-and-140-builds.md#what-the-140-builds-settle) |

The six default-routed ids in ver7–ver13 correspond in classic numbering to baddy props, chests, horses and related handlers. Their default destinations do not independently prove runtime absence of those features; send/receive effects need the separate lab discriminator in App. E#15. [bin] (client-internals/graal2002-and-140-builds.md#what-the-graal-2002-builds-settle)

### 2.5.2.2 Widths read in the public image and in v22

The binding table does not give widths. The rows below are the body-read receipt: handler bodies in the public 2.1.0.0 image for ids 170 to 174, and in v22 for ids 175 to 177. Each row is the payload width read in that body and when the handler applies it. They are server-to-client receives. No client send of those ids was read, and the ver8, ver9, ver10 and ver13 handler bodies were not compared, so these widths are not claimed for the mid-ladder images. [bin] (client-internals/graal2002-and-140-builds.md#receive-layouts-of-ids-170-to-177)

| Id | Image | Layout read there | When | Source |
| ---: | --- | --- | --- | --- |
| 170 | public 2.1.0.0 | one `c` flag; ghost mode on when the value is above 0; a shorter payload is not applied | server sends 170 | [bin] (client-internals/graal2002-and-140-builds.md#receive-layouts-of-ids-170-to-177) |
| 171, 172 | public 2.1.0.0 | one shared comma parser; at least two fields; fields 0 and 1 are the text name and the image name; fields 2 and 3 are floats only when at least four fields are present. After the shared parse, an id-dependent branch calls a distinct callee for each id. 171 updates main-map configuration and 172 minimap configuration, subject to the text-resource guard below | server sends 171 or 172 | [bin] (client-internals/graal2002-and-140-builds.md#receive-layouts-of-ids-170-to-177) |
| 173 | public 2.1.0.0 | the whole payload, no length prefix, stored as the ghost-mode text | server sends 173 | [bin] (client-internals/graal2002-and-140-builds.md#receive-layouts-of-ids-170-to-177) |
| 174 | public 2.1.0.0 | one `c` flag, the same test as 170; the ghost-icon flag | server sends 174 | [bin] (client-internals/graal2002-and-140-builds.md#receive-layouts-of-ids-170-to-177) |
| 175 | v22 | at least two bytes; player id is an `s`; the rest is shot data for that player | only when the current level is the active level | [bin] (client-internals/graal2002-and-140-builds.md#receive-layouts-of-ids-170-to-177) |
| 176 | v22 | no payload bytes; stores 1 in the Kingdoms-mode flag. A further form change was not traced in v22 | server sends 176 | [bin] (client-internals/graal2002-and-140-builds.md#receive-layouts-of-ids-170-to-177) |
| 177 | v22 | no payload bytes; stores 1 in the New-World-mode flag. A further form change was not traced in v22 | server sends 177 | [bin] (client-internals/graal2002-and-140-builds.md#receive-layouts-of-ids-170-to-177) |

The 2.17 to 2.31 layouts already describe the same widths and go further on the 171/172 destination split and on the 176/177 form switch. This read shows those widths are already in the public image and in v22. On the public image, after the shared parse, an id-dependent branch calls a distinct callee for each of 171 and 172. 171 updates main-map configuration and 172 minimap configuration, subject to the text-resource guard below. The ver8 to ver13 handler bodies stay uncompared. [bin] (client-internals/graal2002-and-140-builds.md#receive-layouts-of-ids-170-to-177); [bin] (version-profiles/plo-layouts-217-231.tsv)

In the exact public 2.1.0.0 parser, parsed coordinates start at zero/zero. A three-field payload skips both conversions; at least four fields enable separate per-axis conversions with separate exception paths. A caught conversion failure leaves that axis at zero while the other can parse. This does not establish full numeric-parser compatibility, and parsed defaults do not overwrite previously applied state when the destination text-resource gate fails. [bin] (client-internals/graal2002-and-140-builds.md#public-171172-destination-and-resource-guards)

For the exact public 2.1.0.0 image, the destination read distinguishes separate main-map (171) and minimap (172) state and loaders. Field order stays text name, image name, then optional coordinates when at least four fields are present; extensions do not swap the names. A successful text-resource resolution predicate commits both names and converted coordinates before loading; minimap also updates its image object before the coordinate writes and loader. Later load failure does not roll back that configuration. Failed text resolution preserves all prior names and coordinates, with a possible resource request only when a current context exists and the new text name differs. Configuration is not successful display: rounding, download completion and runtime drawing remain open, and sibling builds do not inherit this guard. [bin][inf] (client-internals/graal2002-and-140-builds.md#public-171172-destination-and-resource-guards)

## 2.5.3 Level data

These messages carry a level to the client: its board, links, signs, chests, baddies and NPCs. Each row gives the id and name, the payload layout and what the client does with it [srv][2.05] (protocol/packet-layouts.md#level-data-server--client).

| Id | Name | Layout | Client action | Source |
| ---: | --- | --- | --- | --- |
| 0 | `PLO_LEVELBOARD` | a run of board changes, each `c x, c y, c w, c h` + w × h `s tile` (row-major), back to back; empty = "use your cached board" | parsing stops when fewer than 4 bytes are left or a run is shorter than `w*h*2+4`; a pending warp to this level completes first | [srv][2.05] (protocol/packet-layouts.md#level-data-server--client) |
| 1 | `PLO_LEVELLINK` | `rest` = `dest x y w h newx newy`, split on spaces | see the rules below | [srv][2.05] (protocol/packet-layouts.md#level-data-server--client); [bin] (version-profiles/plo-levellink-layouts.tsv) |
| 2 | `PLO_BADDYPROPS` | `c id` + BDPROP stream (→ §2.6) | an unknown id creates the baddy; 6.03r7 reads prop ids 0–10 only, and an id of 11 or more ends the message | [srv][2.05] (protocol/packet-layouts.md#level-data-server--client) |
| 3 | `PLO_NPCPROPS` | `i3 id` + NPCPROP stream (→ §2.6); id > 0 | ids below 1000 are level NPCs, created in the object level; 1000 and up are server-wide; a new NPC gets the `playerenters` event if the player is in that level; in 2.05r2 the script property (NPCPROP 1) is applied only when the NPC has no script yet, though its bytes are still consumed | [srv][2.05] (protocol/packet-layouts.md#level-data-server--client) [2.05][bin] (protocol/payload-and-trigger-205r2.md#npc-props-plo-3-and-the-script-property) |
| 4 | `PLO_LEVELCHEST` | `c opened, c x, c y` (whole tiles); if not opened, also `c item, c signindex` | a closed chest with fewer than 5 bytes is dropped; an opened chest draws nothing by itself, so on a board with no chest tiles the short form leaves no trace | [srv][2.05] (protocol/packet-layouts.md#level-data-server--client); [cap] (client-internals/decomp-findings-2026-10-25-l/04-public-server-run.md#why-no-chests-were-drawn) |
| 5 | `PLO_LEVELSIGN` | `c x, c y` (whole tiles) + sign-alphabet text (→ §3) | needs at least 2 bytes | [srv][2.05] (protocol/packet-layouts.md#level-data-server--client) |
| 6 | `PLO_LEVELNAME` | `rest` = level file name | sets the named level, and the object level when there is no NPC server | [srv][2.05] (protocol/packet-layouts.md#level-data-server--client) |
| 7 | `PLO_BOARDMODIFY` | one run: `c x, c y, c w, c h` + w × h `s tile`, row-major | needs `len ≥ w*h*2+4` | [srv][2.05] (protocol/packet-layouts.md#level-data-server--client) |
| 10 | `PLO_ISLEADER` | empty | this client runs the level's baddies and timeouts; ignored unless the player's level is the active level | [srv][2.05] (protocol/packet-layouts.md#level-data-server--client) |
| 17 | `PLO_HORSEADD` | `c x×2, c y×2, c (dir & 3) + 4 × bushes` (bushes capped at 6), `rest` = image | `.gif` is added when the image has no extension | [srv][2.05] (protocol/packet-layouts.md#level-data-server--client) |
| 18 | `PLO_HORSEDEL` | `c x×2, c y×2`; no player id | removes any horse within 2 tiles of that point | [2.05] (protocol/packet-layouts.md#level-data-server--client) |
| 22 | `PLO_ITEMADD` | `c x×2, c y×2, c item` (0–24); optional `s player` in bytes 3–4 | unknown items ignored; with the player id, a dropped sword or shield copies that player's image | [srv][2.05] (protocol/packet-layouts.md#level-data-server--client) |
| 23 | `PLO_ITEMDEL` | `c x×2, c y×2`; no player id | removes the item at exactly that point | [srv][2.05] (protocol/packet-layouts.md#level-data-server--client) |
| 39 | `PLO_LEVELMODTIME` | 2.05: `i5 modtime`, exactly 5 bytes; 2.17 to 2.31: `rest`, unparsed | 2.05 writes the level to its web-level cache (→ §3); 2.17 to 2.31 hand the rest to the active gmap or level object, if one exists | [srv][2.05] (protocol/packet-layouts.md#level-data-server--client); [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 42 | `PLO_NEWWORLDTIME` | `i4 time` (`b0<<21 \| b1<<14 \| b2<<7 \| b3`) | needs at least 4 bytes | [srv][2.05] (protocol/packet-layouts.md#level-data-server--client) |
| 100 | `PLO_RAWDATA` | `i3 length` (→ §2.1.3) | the next *length* bytes are one message | [srv] (protocol/codec-and-framing.md#raw-data-escape); [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 101 | `PLO_BOARDPACKET` | behind 100: `i3 (8194)`, then `c 101` + 4096 × `u16le` raw tile ids + `\n` | replaces the 64 × 64 board | [srv] (protocol/packet-layouts.md#level-data-server--client) |
| 107 | `PLO_BOARDLAYER` | 4.20r8: layer, x, y (each under 64), width and height (1–64), then two bytes per tile; in the lab the five header bytes are raw (a `GCHAR` header lands off the board) and the tiles little-endian, on 4.20r8, 5.12, 5.24r4 and 6.03r7 (→ §3.1) | a board change on a layer; layer 0 also clears the level's pending changes; 5.00r7 raises the script level to at least 5 and passes the data to a script object; first handled by 4.11 | [bin] (protocol/v4x-clients.md#server--client-ids); [bin] (protocol/v5x-clients.md#server--client-ids-500r7); [lab] (formats/gr-v105-fuzz-2026-11-19.md#plo_boardlayer-107-on-the-client-lab); [bin] (protocol/v4x-windows-403r3-411.md#server-messages-the-client-handles) |
| 150 | `PLO_NPCDEL2` | `c n`, n-byte level name, `i3 npc id` | removes that NPC from that level | [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 151 | `PLO_HIDENPCS` | empty | removes NPCs with ids 1 to 999 from the active level (id 0 excluded) | [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 156 | `PLO_SETACTIVELEVEL` | `rest` = level or `.gmap` name | sets the object level; a `.gmap` is loaded and made active; 2.31 then sends any pending `graal://` start parameters once, as a `serverstartparams` trigger action (38) | [srv][2.05] (protocol/packet-layouts.md#level-data-server--client); [bin] (version-profiles/plo-layouts-217-231.tsv); [bin] (protocol/plo-156-setactivelevel-231.md) |
| 185 | `PLO_BOARDHEIGHTS` | `c mapX, c mapY, c blockX, c blockY, c w−1, c h−1`, then w × h cells of 2 raw bytes, row-major | height = `(b0 − 0x20 − 0x32) + (b1 − 0x20) / 128`; written into that gmap cell's height grid from `blockX, blockY`; mapX and mapY must lie in the gmap grid | [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 186 | `PLO_BOARDMODIFY2` | `c mapX, c mapY, c x, c y, c w, c h`, then w × h `s tile`, row-major | tiles replace that gmap cell's board from `x, y`; needs `len ≥ 6 + 2*w*h` | [bin][cap] (version-profiles/plo-layouts-217-231.tsv) |

**Settled question, formerly E#20: the 2.31 step on `PLO_SETACTIVELEVEL` (156).** What the extra routine 2.31 calls after setting the object level on 156 does was open; a static read and two lab runs settled it [bin] (protocol/plo-156-setactivelevel-231.md).

| Part | Discussion | Source |
| --- | --- | --- |
| Earlier guess (wrong) | The step re-binds level-scoped state, such as the gmap neighbour grid, to the new level | [inf] (protocol/unknowns-ledger.md) |
| Settled | The step sends the launch-link start parameters. A 2.31 started with `graal://SERVER/TEXT` sends `TEXT` once, after the first 156 of the session, as `PLI_TRIGGERACTION` (38) named `serverstartparams` with NPC 0 at (0, 0), then forgets it; started without a link, or with `-connect`, it sends nothing. It changes no client state | [bin] (protocol/plo-156-setactivelevel-231.md); [lab] (protocol/lab-baddyprops-ganiscript-156-2026-11-19.md) |
| Also measured | On 2.22 and 2.31, 156 with the current level, a neighbour, an empty or an unknown name changes nothing on screen, and later board and prop messages still land; 156 with a gmap name makes both clients ask for the gmap file (`PLI_UPDATEFILE`) | [lab] (live-runs/fuzz-2026-11-19/README.md) |
| Verdict | Verified: static read confirmed by a run with and without a link | [lab] (protocol/lab-baddyprops-ganiscript-156-2026-11-19.md) |

Links need the most care of the level messages. The rules below give how a link is parsed and when the client takes it, from the binaries and from lab measurements [bin] (version-profiles/plo-levellink-layouts.tsv).

| Rule | Builds | Source |
| --- | --- | --- |
| A link needs at least 5 space-separated fields, else the client raises "Wrong link data!"; `x y w h` are whole tiles read as floats; `newx` and `newy` are fields 5 and 6 or empty, and the literal `-1` becomes `playerx` or `playery` | 2.00, 2.04, 2.05 rev2, 2.17.1, 2.22, 2.31 | [bin] (version-profiles/plo-levellink-layouts.tsv) |
| 2.17.1 and 2.22 also have a helper that builds a default link with `newx` and `newy` preset to `playerx` and `playery`, used for editor and edge cases | 2.17.1, 2.22 | [bin] (version-profiles/plo-levellink-layouts.tsv) |
| `dest` is field 0, so a level name with a space cannot be linked | 2.00 to 2.31 | [bin] (version-profiles/plo-levellink-layouts.tsv) |
| The client takes a link when one point enters its rectangle: the player's centre (x+1.5, y+2), 1 to 1.5 tiles ahead in the walking direction; a 1×1 link off that centre line is walked past. Measured to half a tile in straight walks only | 2.05 rev2 (lab, one fork server) | [cap] (protocol/link-test-2026-11-04.md#result) |
| Only `PLO_BOARDPACKET` carries raw little-endian tiles; every other board message uses GCHAR headers and GSHORT tiles | server | [srv] (protocol/packet-layouts.md#board-modify-correction) |
| 186: bytes after the tiles are not read, so a complete second record in the trailer is not applied; a payload one byte short is dropped silently with no disconnect; a block past column 63 is clipped | 2.22, 2.31 (lab, injected frames; no server seen sending 186) | [cap] (version-profiles/lab-boardmodify2-186-trailer.tsv); [bin][cap] (protocol/packet-ids.md#server--client-plo_); [cap] (client-internals/decomp-findings-2026-10-24-b/07-lab-findings-46-186-200.md#plo_boardmodify2-186-222-and-231-client-reaction-observed-frames-synthetic) |
| In a two-client capture the server sent `PLO_BOARDMODIFY` with the reported bytes to both clients, the reporter included, and 15.0 s later (`respawntime = 15`) sent the original tiles back | 2.05 with GServer-v2 | [cap] (protocol/packet-layouts.md#board-change-on-the-wire-cap) |
| On level entry an empty `PLO_LEVELBOARD` followed the board packet and `PLO_LEVELMODTIME` | 2.05 with GServer-v2 | [cap] (protocol/packet-layouts.md#board-change-on-the-wire-cap) |

### 2.5.3.1 Level send order (pre-2.1 server path)

When a pre-2.1 client enters a level, the server sends the messages above in a fixed order. The steps below give that order. Step 1 is the short path for a level the client already has [srv] (protocol/packet-layouts.md#pre-21-level-sequence-sendlevel141-used-for-205-srv).

| Step | Messages | Source |
| ---: | --- | --- |
| 1 | if the client's cached modtime matches: the board changes since then, and nothing else | [srv] (protocol/packet-layouts.md#pre-21-level-sequence-sendlevel141-used-for-205-srv) |
| 2 | otherwise: `RAWDATA` + `BOARDPACKET`, then `LEVELNAME` (first level only), `LEVELLINK` × n, `LEVELSIGN` × n, `LEVELMODTIME` | [srv] (protocol/packet-layouts.md#pre-21-level-sequence-sendlevel141-used-for-205-srv) |
| 3 | then board changes, `LEVELCHEST` × n, `HORSEADD` × n, `BADDYPROPS` × n, `ISLEADER` (if leader), `NEWWORLDTIME`, `NPCPROPS` × n, and `OTHERPLPROPS` for each player in the level | [srv] (protocol/packet-layouts.md#pre-21-level-sequence-sendlevel141-used-for-205-srv) |

### 2.5.3.2 Which level level data lands on (2.x gmaps)

Level data carries no level name or gmap position: a 2.x client applies it to the level named by the last `PLO_LEVELNAME` (6), and finds the gmap cell from its own 3x3 grid [bin] (protocol/gmap-adjacent-level-target.md#short-answer). The rows below give the target rule; the `LEVELNAME` rule was read in 2.17.1, 2.22 and 2.31, the rest in 2.22.

| Rule | Builds | Source |
| --- | --- | --- |
| 6 sets the named level by looking the name up in the client's level list, dropping any path before the last `/` or `\` and ignoring ASCII case; it never creates a level, and data after an unknown name is dropped | 2.17.1, 2.22, 2.31 | [bin] (protocol/gmap-adjacent-level-target.md#how-the-client-picks-the-target-level-bin) |
| 6 with a `.gmap` name: nothing changes if the named level is already the player's own; otherwise the lookup fails and the named level is cleared | 2.17.1, 2.22 | [bin][inf] (protocol/gmap-adjacent-level-target.md#how-the-client-picks-the-target-level-bin) |
| 6 with the player's current gmap name sets the named level to the player's own level; any other `.gmap` name is ignored | 2.31 | [bin] (protocol/gmap-adjacent-level-target.md#how-the-client-picks-the-target-level-bin) |
| `BOARDPACKET` empties the named level's links and signs, copies the 64x64 tiles into it and redraws its grid cell; with no named level the board is dropped, except that it finishes a waiting warp when the named level is the player's or the last 6 text equals the warp's level name | 2.22 | [bin] (protocol/gmap-adjacent-level-target.md#how-the-client-picks-the-target-level-bin) |
| `LEVELBOARD` (0), `LEVELLINK` (1), `LEVELCHEST` (4), `LEVELSIGN` (5), `BOARDMODIFY` (7) and `LEVELMODTIME` (39) act on the named level and do nothing without one (0 also finishes a waiting warp) | 2.22 | [bin] (protocol/gmap-adjacent-level-target.md#how-the-client-picks-the-target-level-bin) |
| Before it sends 35 for a neighbour it has no object for, the client creates an empty level under the `LEVELNAMES` name and adds it to the list 6 searches; 35 carries the cached modtime and the name in lower case with no path | 2.22 | [bin] (protocol/gmap-adjacent-level-target.md#what-the-client-does-before-it-sends-35-bin) |
| 49 with a `.gmap` name and `LEVELNAMES` loaded: the cell bytes are clamped, the cell's level becomes the player's level at once without waiting for a board, the named level is cleared and the last 6 text becomes the gmap name | 2.22 | [bin] (protocol/gmap-adjacent-level-target.md#the-warp-and-the-gmap-file-bin) |
| 49 with a `.gmap` that is not on disk loads no `LEVELNAMES` and leaves the warp waiting under the gmap name: the loading-screen hang; a once-per-session file push is not enough when `saveimages` is off | 2.22 (pre-3.0) | [bin] (protocol/gmap-adjacent-level-target.md#the-warp-and-the-gmap-file-bin); [bin][cap] (protocol/gmap-file-on-warp.md) |
| 14 with a `.gmap` name always lands in the first `LEVELNAMES` entry (top-left cell); 2.17.1, 2.22, 2.31 and the 2.1 test builds handle 49, so a server should use 49 for gmaps | 2.1 test to 2.31 | [bin] (protocol/gmap-adjacent-level-target.md#the-warp-and-the-gmap-file-bin) |
| `PLO_SETACTIVELEVEL` (156) with the gmap name makes the client ask for the gmap file (`PLI_UPDATEFILE`, 34); 156 with the current level, a neighbour, an empty or an unknown name gets no reply; no 156 changed the screen, the level NPC's script kept running, and later board changes and props landed | 2.22, 2.31 | [lab] (live-runs/fuzz-2026-11-19/README.md#2-plo_setactivelevel-156-on-222-and-231) |
| A working reply to 35: `LEVELNAME <neighbour as sent>`, then the board, links and signs (or an empty `LEVELBOARD` when the copy is current), chests, `LEVELMODTIME`, then `LEVELNAME <the player's cell level>` | 2.17.1, 2.22, 2.31 | [bin][inf] (protocol/gmap-adjacent-level-target.md#the-sequence-that-works-on-2171-222-and-231) |
| GServer-v2's classic type-0 path (2.17 and older) writes 6 only for the first level of a session and always warps with 14, so neighbour boards and links land on the player's own level; its gen-5 path frames each reply with the name but ends with the gmap name, which leaves no named level on 2.17.1 and 2.22; a 2.17.1 lab run showed neighbour walls drawn on the player's own cell (→ §2.5.3.2) | server | [srv][bin][inf] (protocol/gmap-adjacent-level-target.md#what-gserver-v2-sends-srv); [lab] (protocol/lab-appe-hosta-2026-11-20.md#neighbour-overwrite-on-2171-e13) |

**Settled question, formerly E#13: Gmap neighbour overwrite on classic-login 2.x clients.** Whether GServer-v2's classic path makes 2.17 and older clients copy each gmap neighbour onto the player's own level was predicted by a static read; a lab run settled it [lab] (protocol/lab-appe-hosta-2026-11-20.md#neighbour-overwrite-on-2171-e13).

| Part | Discussion | Source |
| --- | --- | --- |
| Prediction | With stock framing, a 2.17.1 client on a 2 x 2 gmap shows neighbour boards on its own level; ending each neighbour reply with the player's cell name cures it | [srv][inf] (protocol/gmap-adjacent-level-target.md#what-gserver-v2-sends-srv) |
| Settled | 2.17.1 asks for the three neighbours with 35, the server answers each board with no `PLO_LEVELNAME` before it, and the player's own all-grass cell then shows neighbour walls at its edge. 2.22 on the same server gets every neighbour framed by `LEVELNAME` and draws them in place | [lab] (protocol/lab-appe-hosta-2026-11-20.md#neighbour-overwrite-on-2171-e13) |
| Verdict | Verified: the overwrite happens with the stock classic path | [lab] (protocol/lab-appe-hosta-2026-11-20.md#neighbour-overwrite-on-2171-e13) |
| Left over | The fixed-framing leg, which needs a server change; 2.17.1 sends no 35 when the `.gmap` is fetched after the warp, and sends cached modtimes when neighbours are cached | [lab] (protocol/lab-appe-hosta-2026-11-20.md#neighbour-overwrite-on-2171-e13) |

## 2.5.4 Players and the local player

These messages describe the players: the local player and everyone else on the level. Each row gives the layout and the client's action. Note the change in the width of the player id after 1.35 [srv][2.05] (protocol/packet-layouts.md#player-state-server--client).

| Id | Name | Layout | Client action | Source |
| ---: | --- | --- | --- | --- |
| 8 | `PLO_OTHERPLPROPS` | `s id` + PLPROP stream (→ §2.6); at least 2 bytes; original 1.21–1.35 read a one-byte `c id` instead | an unknown id creates the player | [srv][2.05] (protocol/packet-layouts.md#player-state-server--client) [bin] (protocol/player-props.md#player-npc-and-baddy-properties) |
| 9 | `PLO_PLAYERPROPS` | PLPROP stream for the local player, no id (→ §2.6) | applies the props | [srv][2.05] (protocol/packet-layouts.md#player-state-server--client) |
| 14 | `PLO_PLAYERWARP` | `c x×2, c y×2`, `rest` = level | the warp stays pending until the level data arrives | [srv][2.05] (protocol/packet-layouts.md#player-state-server--client) |
| 15 | `PLO_WARPFAILED` | `rest` = level | 2.05 ignores the text and shows a short failed-warp state | [srv][2.05] (protocol/packet-layouts.md#player-state-server--client) |
| 16 | `PLO_DISCMESSAGE` | `rest` = text | stored as the disconnect reason; the server then closes the connection | [srv][2.05] (protocol/packet-layouts.md#player-state-server--client) |
| 25 | `PLO_SIGNATURE` | `c v` | 1: the client quits; 0: it quits unless the connected host is the loopback address; other values ignored | [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 28 | `PLO_FLAGSET` | `rest` = `name` or `name=value` | adds the flag only if it is not already set | [srv][2.05] (protocol/packet-layouts.md#player-state-server--client) |
| 31 | `PLO_FLAGDEL` | `rest` = flag name | removes the flag | [srv][2.05] (protocol/packet-layouts.md#player-state-server--client) |
| 38 | `PLO_PUSHAWAY` | `c dx, c dy`, each `v/16 − 4` (±2 tiles in 1/16 steps) | ignored unless the player's level is the active level | [srv][2.05] (protocol/packet-layouts.md#player-state-server--client); [srv] (protocol/packet-ids.md#server--client-plo_) |
| 40 | `PLO_HURTPLAYER` | `s attacker, c dx, c dy, c power`, optional `i3 npc` | see → §2.5.5 | [srv][2.05] (protocol/packet-layouts.md#player-state-server--client) |
| 49 | `PLO_PLAYERWARP2` | `c x×2, c y×2, c z` (unused), `c gmapX, c gmapY`, `rest` = level | gmapX and gmapY apply only when the level name ends in `.gmap`: they are clamped to the grid and the name is replaced by that cell's level | [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 154 | `PLO_FREEZEPLAYER2` | empty | freezes the local player for 600 ticks unless unfrozen; skipped while some dialogs are open | [srv][2.05] (protocol/packet-layouts.md#player-state-server--client); [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 155 | `PLO_UNFREEZEPLAYER` | empty | unfreezes the local player | [srv][2.05] (protocol/packet-layouts.md#player-state-server--client) |
| 168 | `PLO_ONLINEMODE` (was `PLO_UNKNOWN168`; proposed `PLO_LOGGEDIN`) | payload ignored | resets the local player; sent by the login server | [bin] (protocol/packet-ids.md#server--client-plo_); [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 170 | `PLO_GHOSTMODE` | `c flag` | 2.17 to 2.31: ghost mode on when the flag is above 0; 5.00r7: stored as the connection mode, and a change resets a player field | [bin] (version-profiles/plo-layouts-217-231.tsv); [bin] (protocol/v5x-clients.md#server--client-ids-500r7) |
| 173 | `PLO_GHOSTTEXT` | `rest` = text | stored as the ghost-mode text | [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 174 | `PLO_GHOSTICON` | `c flag` | shows the ghost icon when the flag is above 0 | [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 181 | `PLO_PLAYERNOUDP` (was `PLO_UNKNOWN181`) | `s player id, c toggle`; at least 3 bytes | sets a flag on that player; while set, the client leaves the player out of its peer-to-peer UDP sends | [bin] (protocol/plo-181-player-noudp.md); [bin] (version-profiles/plo-layouts-217-231.tsv); [bin] (protocol/unknown-ids-2026-11-06.md) |
| 55, 56 | `PLO_ADDPLAYER`, `PLO_DELPLAYER` | GServer-v2 `master` writes 55 as `s id`, `str account`, then prop pairs (nickname, `PLPROP_UNKNOWN81` + type byte), and 56 as `s id`; sent to RCs | ignored by 5.07 and later | [srv] (protocol/packet-ids.md#server--client-plo_); [srv] (protocol/gserver-v2-master-handlers.md) |

A player exists for a client as soon as an 8 arrives with an id it has not seen. A replay of the server's own other-player message under a made-up id draws a new player on 6.03r7: the server does not need to know the player, and the peer-to-peer UDP channel plays no part. Of the roughly 70 props in that message, 6.03r7 draws the player only once it has prop 10 (`GANI`); the level and join props alone, or with sprite, status, head and body, draw nothing [lab] (protocol/probe-targets-2026-11-18.md#what-makes-603r7-draw-another-player-2026-11-19).

## 2.5.5 Combat and level objects

These are the server's copies of the client actions in → §2.4.5; each carries the sender's `s player id` unless the row says otherwise.

| Id | Name | Layout | Client action | Source |
| ---: | --- | --- | --- | --- |
| 11 | `PLO_BOMBADD` | `s player, c x×2, c y×2, c power, c fuse` | power = `v & 7`; the value 8 (bit 3) marks the bomb as that player's | [srv][2.05] (protocol/packet-layouts.md#combat-and-objects-both-directions) |
| 12 | `PLO_BOMBDEL` | `c x×2, c y×2`; no player id | removes the bomb at exactly that point | [srv][2.05] (protocol/packet-layouts.md#combat-and-objects-both-directions) |
| 19 | `PLO_ARROWADD` | `s player` + the 5 bytes of `PLI_ARROWADD` | needs at least 5 bytes; the last byte is decoded as `b − 33` | [srv][2.05] (protocol/packet-layouts.md#combat-and-objects-both-directions) |
| 20 | `PLO_FIRESPY` | `s player, c (a × 8 + b)` | only `a` is used | [srv][2.05] (protocol/packet-layouts.md#combat-and-objects-both-directions) |
| 21 | `PLO_THROWCARRIED` | `s player` | dropped when the player is unknown | [srv][2.05] (protocol/packet-layouts.md#combat-and-objects-both-directions) |
| 27 | `PLO_BADDYHURT` | `c id, c (dx + 4) × 16, c (dy + 4) × 16, c power` | applied only by the level leader | [srv][2.05] (protocol/packet-layouts.md#combat-and-objects-both-directions) |
| 36 | `PLO_EXPLOSION` | `s player, c radius, c x×2, c y×2, c power` | power `& 7` clamped to 1–3; 8 (bit 3) = owned | [srv][2.05] (protocol/packet-layouts.md#combat-and-objects-both-directions) |
| 40 | `PLO_HURTPLAYER` | `s attacker, c dx, c dy, c power`, optional `i3 npc` | see the rules below | [srv][2.05] (protocol/packet-layouts.md#hits-205) |
| 46 | `PLO_HITOBJECTS` | `s player, c power, c x×2, c y×2`, optional `i3 npc` | see the rules below | [srv][2.05] (protocol/packet-layouts.md#hits-205) |
| 48 | `PLO_TRIGGERACTION` | `s player, i3 npc, c x×2, c y×2`, `rest` = `action` or `action,params`; more than 5 bytes | fires `action` on the local player's scripts when the source is within 10 tiles; split at the first comma. For the player's own weapons 2.05r2 also requires the target strictly within 2 tiles of the player's (1.5, 2) anchor on each axis and a source other than the local player; accepted events are queued and duplicates of a pending name dropped | [srv][2.05] (protocol/packet-layouts.md#hits-205) [2.05][bin] (protocol/payload-and-trigger-205r2.md#receiving-plo-48) |
| 175 | `PLO_SHOOT` | `s player id`, `rest` = shot data; 5.0.0.7: `i3 shooter`, `c x×2`, `c y×2`, `c z+50`, `c angle`, `c zangle`, `c power`, gani, shoot params (protocol/shoot-5007.md) | only when the current level is the active level | [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 191 | `PLO_SHOOT2` | 4.20r8: x, y, z, three angle and speed values, a gani name with optional parameters, then a script string; 5.0.0.7: `s player id`, X2-style `s x, s y, s z` in pixels, `c offsetx, c offsety`, `c angle, c zangle, c power`, 2-byte X2-style gravity /256, `c` gani length + gani, `c` length + shoot params | a projectile | [bin] (protocol/v4x-clients.md#server--client-ids); [bin] (protocol/shoot-5007.md#plo_shoot2-191-received-bin) |

The table above names the combat messages. The rules below give how 2.05 decodes their bytes and when a hit actually lands [2.05] (protocol/packet-layouts.md#hits-205).

| Rule | Builds | Source |
| --- | --- | --- |
| `PLO_HURTPLAYER`: `dx`, `dy` decode as `(v − 0x60) / 16` (knockback −4 to 4) and `power` as `(v − 32) / 2` hearts, capped at 1.0 | 2.05 | [2.05] (protocol/packet-layouts.md#hits-205) |
| With 6 or more bytes after the player id, the hit came from an NPC (`i3`), and distance is measured from that NPC | 2.05 | [2.05] (protocol/packet-layouts.md#hits-205) |
| A hit applies only when the attacker (player or NPC) is within 10 tiles and the local player can be hurt at that moment | 2.05 | [2.05] (protocol/packet-layouts.md#hits-205) |
| `PLO_HITOBJECTS`: `power` is `(v − 32) / 2`, capped at 1.0; it hurts the local player only when the player's centre is within 2 tiles of `(x, y)` on each axis | 2.05 | [2.05] (protocol/packet-layouts.md#hits-205) |
| 40 and 46 share one handler, with one flag that picks the layout; the same handler takes UDP id 21 (→ §2.9) | 2.05 | [2.05] (protocol/packet-layouts.md#hits-205) |
| The trigger-action coordinates are half-tiles, not whole tiles as in the server source | 2.05 | [2.05] (protocol/packet-layouts.md#differences-from-gserver-worth-knowing-205) |

How damage is applied after a hit is in → §4.3.

## 2.5.6 NPCs, weapons and scripts

These messages move, script and remove NPCs and hand out weapons. Rows marked unmeasured are ids the server defines but no surviving client has been read for [srv] (protocol/packet-ids.md#server--client-plo_).

| Id | Name | Layout | Client action | Source |
| ---: | --- | --- | --- | --- |
| 24 | `PLO_NPCMOVED` | `i3 npc id`, `c x·2`, `c y·2`, `rest` = image name | 2.05r2: an unknown id is ignored; removes the NPC from every loaded level's NPC list, then sets its image (none if the name is under 3 characters) and its X/Y in half tiles | [bin] (protocol/plo-24-29-30-45-205r2.md) |
| 26 | `PLO_NPCACTION` | `i3 npc id`, `rest` = script text to the end of the message (no length prefix, `§` line breaks) | handled by 1.28 beta 2 to 2.03; replaces the script of a known server-wide NPC (id ≥ 1000; level NPCs and unknown ids are ignored), clears its compiled script, then fires `playerenters` if the NPC is in the active level and the player is there; the SCRIPT prop cannot do this because it is ignored once an NPC has a script | [bin][lab] (client-internals/npcaction.md); [bin] (client-internals/decomp-findings-2026-10-24-c/04-plo-server-to-client.md#set-growth) |
| 29 | `PLO_NPCDEL` | `i3 npc id` | 2.05r2: an unknown id is ignored; the NPC is removed from the global and level lists, the carry slot and the NPC chooser list, then freed | [bin] (protocol/plo-24-29-30-45-205r2.md) |
| 33 | `PLO_NPCWEAPONADD` | `str name` + NPCPROP stream (normally `c 0` IMAGE + `str image`, `c 1` SCRIPT + `s len` + GS1 text) | a name the player already has is ignored; the weapon gets the `playerenters` event; a script line break is `§`, byte `A7` from a latin-1 server and `C2 A7` from a UTF-8 server | [srv][2.05] (protocol/packet-layouts.md#weapons); [cap] (client-internals/decomp-findings-2026-10-25-l/04-public-server-run.md#weapon-scripts-and-line-breaks) |
| 34 | `PLO_NPCWEAPONDEL` | `rest` = weapon name | removes the weapon | [srv][2.05] (protocol/packet-layouts.md#weapons) |
| 43 | `PLO_DEFAULTWEAPON` | `c item index` (0–24: a built-in weapon such as bow, bomb, sword) | adds the built-in weapon | [srv][2.05] (protocol/packet-layouts.md#weapons) |
| 44 | `PLO_HASNPCSERVER` | empty | the client stops applying NPC props itself | [bin] (protocol/packet-ids.md#server--client-plo_); [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 131 | `PLO_NPCBYTECODE` | `i3 code`, bytecode | script and class registration: 3.153 registers classes (`joinedclasses`) and `public.` variables from it, with 132 and 133 (→ §8) | [srv] (protocol/packet-ids.md#server--client-plo_); [bin] (protocol/v3x-clients.md#server--client-ids-handled) |
| 133 | `PLO_UNKNOWN133` (beta4 gserver: `PLO_CLASSBYTECODE`) | `str name`, rest = compiled class script | creates or updates the named class; `public.` functions become callable from outside; 3.153 to 5.12 | [bin] (protocol/unknown-ids-2026-11-06.md) |
| 134 | `PLO_GANISCRIPT` | gani text (3.153); compiled gani script (GServer-v2) | 3.153 parses the gani text in place. GServer-v2 answers `PLI_UPDATEGANI` (157) with the gani's script as bytecode in 134, only when an NPC server runs and the checksum differs; a forged 134 behind `PLO_RAWDATA` makes 6.03r7 fetch and load the named gani, as 195 does. On 4.20r8, 5.24r4 and 6.03r7 a valid compiled body runs (events fire), a corrupt or empty one is ignored; there is no checksum in the packet (→ §2.5.6) | [srv] (protocol/packet-ids.md#server--client-plo_); [bin] (protocol/v3x-clients.md#server--client-ids-handled); [lab] (protocol/probe-targets-2026-11-18.md#195-round-2-2026-11-19); [lab] (protocol/lab-baddyprops-ganiscript-156-2026-11-19.md#compiled-gani-scripts-on-603r7-646) |
| 140 | `PLO_NPCWEAPONSCRIPT` | `s info_length`, script | class and weapon script delivery (→ §8) | [srv] (protocol/packet-ids.md#server--client-plo_); [bin] (protocol/v5x-clients.md#server--client-ids-500r7) |
| 165 | `PLO_MOVE` | `i3 npc id` (> 0), then complete 7-byte records: `c x×2, c y×2, c (dx+50)×2, c (dy+50)×2, s duration×20, c options` | passed to the NPC movement routine; an unknown NPC is not created and an incomplete trailing record is ignored | [bin] (version-profiles/plo-layouts-217-231.tsv) [2.05][bin] (protocol/payload-and-trigger-205r2.md#npc-movement-plo-165) |
| 166 | `PLO_SHOWIMGNPC` | `i3 npc id`, `rest` = props | applies the props to that NPC in the active level | [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 189 | `PLO_MOVE2` | `i3 npc id`, `rest` | as 165, with an extra flag set | [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 193 | `PLO_WEAPONHASH` (was `PLO_UNKNOWN193`; proposed `PLO_WEAPONCRC`) | `i5` CRC32, `rest` = weapon name | raises the script level to at least 3; loads `weblevels/weapons/<name>.code` if its zlib CRC32 matches, else asks for the script with `PLI_UPDATESCRIPT` (158); 4.04r2 to 5.12 | [bin] (protocol/unknown-ids-2026-11-06.md); [bin] (protocol/v4x-clients.md#server--client-ids); [bin] (protocol/v5x-clients.md#server--client-ids-500r7) |
| 194 | `PLO_RESETCLIENT` (was `PLO_CLEARWEAPONS`) | empty; precedes the weapon list | 4.20r8 clears its weapon and class script lists; 5.00r7 clears every loaded level and the level caches | [srv] (protocol/packet-ids.md#server--client-plo_); [bin] (protocol/v4x-clients.md#server--client-ids); [bin] (protocol/v5x-clients.md#server--client-ids-500r7) |
| 195 | `PLO_LOADGANI` | `str gani`, then a list of gani header lines (`SETBACKTO name`, `LOOP`, `CONTINUOUS`, `SINGLEDIRECTION`, `DEFAULT*`) | loads the named gani if it is not loaded and overrides the file's header values for that gani name, for every player that plays it; the newest value wins (→ §2.5.6.1) | [srv] (protocol/packet-ids.md#server--client-plo_); [bin] (protocol/v4x-clients.md#server--client-ids); [lab] (protocol/probe-targets-2026-11-18.md#plo_loadgani-195-the-setbackto-list-2026-11-19) |
| 196 | (no gs2lib name) | as 193 | 4.20r8 reads it and does nothing else | [bin] (protocol/v4x-clients.md#server--client-ids) |
| 197 | `PLO_LOADSCRIPT` | a list `type,name,saveToDisk,desKey,crc32`; type weapon, npc, class or gani; the key is two `i5` | script delivery (→ §8) | [srv] (protocol/packet-ids.md#server--client-plo_); [bin] (protocol/v5x-clients.md#server--client-ids-500r7) |

**Settled question, formerly E#21: Whether a compiled gani script (`PLO_GANISCRIPT`, 134) runs.** Whether 4.x to 6.x run a valid compiled GS2 gani script sent in 134 was open, because no lab had sent a real compiled body [lab] (protocol/lab-baddyprops-ganiscript-156-2026-11-19.md).

| Part | Discussion | Source |
| --- | --- | --- |
| Before | GServer-v2 answers `PLI_UPDATEGANI` (157) with 134 only when an NPC server runs and the checksum differs; our build sent none, and a forged 134 made 6.03r7 load the gani like a 195 | [lab][srv] (protocol/probe-targets-2026-11-18.md) |
| Settled | The body is a `GCHAR` name length, the gani name and the compiled script; the packet has no checksum field. A valid body compiled by seihai-core runs on 6.03r7, 4.20r8 and 5.24r4: the client fetches the gani (23 and 157), then `onCreated` and `onTimeout` fire. A body with one flipped byte, or an empty script part, fires nothing and crashes nothing | [lab] (protocol/lab-baddyprops-ganiscript-156-2026-11-19.md) |
| Verdict | Verified on three builds | [lab] (protocol/lab-baddyprops-ganiscript-156-2026-11-19.md) |
| Left over | 5.12 was not run | [lab] (protocol/lab-baddyprops-ganiscript-156-2026-11-19.md) |

One rule separates the old script path from the new one [srv] (protocol/packet-layouts.md#weapons).

| Rule | Builds | Source |
| --- | --- | --- |
| For v4 and later clients the server replaces the script prop with `NPCPROP_CLASS` and sends GS2 bytecode; 2.05 never sees that path | server | [srv] (protocol/packet-layouts.md#weapons) |

### 2.5.6.1 Gani header overrides (195) in the lab

A probe proxy sent 195 into live loopback sessions of 4.20r8, 5.12, 5.24r4 and 6.03r7 under Wine and Linux, and of 2.22 and 2.31 for comparison. The client's own gani reports (prop 10 in its props messages), its file requests and screenshots showed what each list did. The four 4.x to 6.x clients behaved the same wherever the test could be read [lab] (protocol/probe-targets-2026-11-18.md#plo_loadgani-195-the-setbackto-list-2026-11-19).

| Observation | Builds | Source |
| --- | --- | --- |
| `kick "SETBACKTO sit"` makes `kick` fall back to `sit`; a gani with no `SETBACKTO` of its own gets one; `"SETBACKTO "` with no target means no fallback; an empty list changes nothing | 4.20r8, 5.24r4, 6.03r7 | [lab] (protocol/probe-targets-2026-11-18.md#plo_loadgani-195-the-setbackto-list-2026-11-19) |
| `LOOP`, `CONTINUOUS` and `SINGLEDIRECTION` are taken too; a later 195 without `LOOP` does not undo it; `CONTINUOUS` stops a re-set gani from restarting | 5.12, 5.24r4, 6.03r7 | [lab] (protocol/probe-targets-2026-11-18.md#195-round-2-2026-11-19) |
| `DEFAULT*` lines had no visible effect and caused no image request, for the own player, another player and a level NPC (→ §2.5.6.1) | 6.03r7 | [lab] (protocol/probe-targets-2026-11-18.md#195-round-2-2026-11-19) |
| `DEFAULTHEAD`, `DEFAULTBODY`, `DEFAULTATTR1` to 3, `DEFAULTSHIELD`, `DEFAULTSWORD`, `DEFAULTHORSE`, `DEFAULTPARAM1` and `SPRITE`, each naming a unique file, were never fetched, and the own player's idle, walk and sit drew as without them; an NPC with `showcharacter` and no head of its own was not tried | 6.03r7, 4.20r8 | [lab] (live-runs/fuzz-2026-11-19/README.md#3-plo_loadgani-195-default-lines-on-603r7-and-420r8) |
| The newest value wins: a later 195 replaces an earlier one, and with two `SETBACKTO` lines in one list the last wins; two 195s in one frame both apply | 4.20r8 to 6.03r7 | [lab] (protocol/probe-targets-2026-11-18.md#195-round-2-2026-11-19) |
| A 195 for a gani the client has not loaded makes it ask for `<name>.gani` (23) and send 157; the file's header then replaces the 195, so a 195 sent before the gani loads is lost. That is why a server sends 195 in answer to 157 | 4.20r8 to 6.03r7 | [lab] (protocol/probe-targets-2026-11-18.md#195-round-2-2026-11-19) |
| Names are case-insensitive; `kick.gani` is a different name (the client asks for `kick.gani.gani`); unknown keywords and `SETBACKTOsit` are ignored and the rest of the list applies; a NUL byte ends the target name in that run | 6.03r7 | [lab] (protocol/probe-targets-2026-11-18.md#195-round-2-2026-11-19) |
| Chains play through (`kick` → `hurt` → `sit`); a `SETBACKTO` to a missing gani is followed and the file requested; a self-reference repeats the gani | 6.03r7 | [lab] (protocol/probe-targets-2026-11-18.md#195-round-2-2026-11-19) |
| The override is per gani name for everyone: another player that played `kick` after `kick "SETBACKTO dead"` ended lying dead | 6.03r7 | [lab] (protocol/probe-targets-2026-11-18.md#195-round-2-2026-11-19) |
| Without any 195 the clients still use the file's own `SETBACKTO`, so for ganis the client has as files the server's 195 is redundant | 4.20r8, 5.24r4, 6.03r7 | [lab] (protocol/probe-targets-2026-11-18.md#plo_loadgani-195-the-setbackto-list-2026-11-19) |
| `NUL ff 80` inside a `SETBACKTO` name: `hurt` falls back to a gani named `00 ff 80`, so the NUL is kept as part of the name; seen natively and under Wine, and in a native 5.24r4 control run; only one earlier Wine run of 5.24r4 showed no fallback | 4.03r3, 4.04r2, 4.11, 5.00r7, 5.24r3, 5.24r4, 5.30r3, 5.31r4 | [lab] (protocol/fuzz-4x-5x-win-2026-11-19.md#plo_loadgani-195) |
| 300 empty items, a 3000-byte item and a 60 KB list caused no crash | 6.03r7 | [lab] (protocol/probe-targets-2026-11-18.md#195-round-2-2026-11-19) |
| 2.22 and 2.31 ignore 195: they never send 157 or ask for gani files, and every fallback stays at the file default | 2.22, 2.31 | [lab] (protocol/probe-targets-2026-11-18.md#195-round-2-2026-11-19) |

**Settled question, formerly E#22: `DEFAULT*` lines in `PLO_LOADGANI` (195).** What the `DEFAULT*` header lines do when a server sends them in 195 was open; three lab cases settled it for play [lab] (protocol/probe-targets-2026-11-18.md).

| Part | Discussion | Source |
| --- | --- | --- |
| Settled | `DEFAULTHEAD`, `DEFAULTBODY`, `DEFAULTATTR1` to `3`, `DEFAULTSHIELD`, `DEFAULTSWORD`, `DEFAULTHORSE` and `DEFAULTPARAM1` change nothing and fetch no file: for the player's own character on 6.03r7 and 4.20r8 (idle shots pixel-identical to the plain shot), for another player with no head or body set, and for a level NPC showing a character | [lab] (protocol/probe-targets-2026-11-18.md); [lab] (live-runs/fuzz-2026-11-19/README.md) |
| Inferred | They are the gani editor's preview images, kept in the header so the file is self-describing | [inf] (protocol/probe-targets-2026-11-18.md) |
| Verdict | Verified for play on 4.20r8 and 6.03r7, including the headless case where a default would be used; the editor-preview purpose is inferred | [lab] (live-runs/fuzz-2026-11-19/README.md) |
| Left over | A static read of the header parser's `DEFAULT*` cases; 6.1.1.3 and 6.037 | [inf] (protocol/unknowns-ledger.md) |

So the working role of 195 is "load this gani now and apply these header overrides". In every path the lab server can build, its `SETBACKTO` repeats the file's own; the GServer-v2 source says 4.x and later need it, most likely for ganis whose script reaches the client compiled in 134 [lab][inf] (protocol/probe-targets-2026-11-18.md#195-round-2-2026-11-19).

**5.00r7 and 5.12 handle both script paths.** Classic delivery (193 hash, 132 weapon, 133 class) runs from 3.153 to 5.12; modern delivery (197 descriptor, 140 body) from 5.00r7 on. Never send 132/133/193 to 5.24 or later, and never 197/140 to 4.x. Which path a stock world used for 5.00r7 and 5.12 is open; preferring the classic path on them is a server policy. [bin][inf] (protocol/scripted-weapons-5x-status.md)

## 2.5.7 Files and update packages

The download sequence, sizes and failure handling are in → §2.7.

| Id | Name | Layout | Client action | Source |
| ---: | --- | --- | --- | --- |
| 30 | `PLO_FILESENDFAILED` | `rest` = file name | 2.05r2: releases the name from the request lists (→ §2.7) and hands an empty, zero-length file of that name to the file-received routine (a failed `.gani` becomes an empty animation) | [bin] (protocol/plo-24-29-30-45-205r2.md) |
| 45 | `PLO_FILEUPTODATE` | `rest` = file name | 2.05r2: only releases the name from the request lists (→ §2.7); no file is created | [bin] (protocol/plo-24-29-30-45-205r2.md) |
| 68 | `PLO_LARGEFILESTART` | `rest` = file name | stores the name; 2.31 also clears the stored size | [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 69 | `PLO_LARGEFILEEND` | `rest` = file name | if it equals the stored name, the accumulated stream is processed as one received file | [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 84 | `PLO_LARGEFILESIZE` | `i5 size` | stored | [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 102 | `PLO_FILE` | behind 100; exact 2.05r2 counted layout → §2.7.9 | a received file; persistence limits are build/fixture-specific | [srv] (protocol/codec-and-framing.md#raw-data-escape); [2.05][bin] (protocol/file-205r2-prefix-lf.md) |
| 105 | `PLO_UPDATEPACKAGESIZE` | package name and an `i5` size | sets a size or modification time on a cached object | [bin] (protocol/v4x-clients.md#server--client-ids); [bin] (protocol/v5x-clients.md#server--client-ids-500r7) |
| 106 | `PLO_UPDATEPACKAGEDONE` | `rest` = package name (GServer-v2 `master`) | fires `onUpdatePackageDownloaded`, and `onPackagesDownloadComplete` after the last one; 4.20r8 restarts itself when its own executable was in a package | [bin] (protocol/v4x-clients.md#server--client-ids); [bin] (protocol/v5x-clients.md#server--client-ids-500r7); [srv] (protocol/gserver-v2-master-handlers.md) |
| 109 | `PLO_HTTPDOWNLOAD` (was `PLO_UNKNOWN109`; proposed `PLO_DOWNLOADURL`) | `i5` time, then a `c`-length string A (local name) and a `c`-length string B (URL) | fetches B over HTTP(S) and stores it as A with that mod time; a file redirect; 5.24r4 to 6.03r7 (not 4.x / 5.12); first-string scheme-check open | [bin] (protocol/plo-109-httpdownload.md); [bin] (protocol/unknown-ids-2026-11-06.md); [bin][inf] (protocol/v6x-clients.md#server--client-ids-601-603) |
| 111 | `PLO_SETNETCOOKIE` | `rest`, no fields | written byte for byte to `creationtime.dat` in the client's folder, replacing it; nothing is sent back | [bin][inf] (protocol/v6x-clients.md#server--client-ids-601-603) |
| 187 | `PLO_UPDATEPACKAGEISUPDATED` | `rest` = file name + `\n` (GServer-v2 `master`) | a package-update message; GServer-v2 `master` sends it when an RC uploads a new version of an existing game file | [srv] (protocol/packet-ids.md#server--client-plo_); [srv] (protocol/gserver-v2-master-handlers.md) |
| 198 | `PLO_SERVEROPTIONS` | `i5` value | stored on the connection; nothing else in 6.03 reads it | [bin] (protocol/v6x-clients.md#server--client-ids-601-603) |

**Open on 5.12.** Every missing art request in the 5.x/6.x black-screen lab got one 30, but no counting decode shows exactly one 30 per missing name on 5.12, nor how 5.12 treats the empty file afterwards. [lab][bin] (protocol/filesendfailed-512-status.md) The client-side builders of C→S 47 and 159 on 4.20r8 to 6.03r7 are unread, so which of the two GServer-v2 readings of 159 a client writes is open; cold start asks for `basepackage.gupd` with id 23 and a cached copy is checked with id 47 and its CRC-32 on 4.x. [live][srv] (protocol/update-packages-focus-status.md)

## 2.5.8 Messages, windows and modes

Chat display and the private-message rules are in → §2.8.

| Id | Name | Layout | Client action | Source |
| ---: | --- | --- | --- | --- |
| 13 | `PLO_TOALL` | `s player id, str message` | shown as a toall message | [srv][2.05] (protocol/chat-pm-rc.md#toall) |
| 32 | `PLO_SHOWIMGPLAYER` | `s sender id` + the sender's id 24 payload, relayed unchanged | no visible reaction to any tested payload (→ §2.4.9) | [cap] (protocol/packet-ids.md#server--client-plo_); [cap] (version-profiles/lab-showimg24-relay.tsv) |
| 35 | `PLO_RC_ADMINMESSAGE` | `rest` = `Admin <account>:` + `0xA7` + text | shown as an admin message | [srv][2.05] (protocol/chat-pm-rc.md#admin-and-staff) |
| 37 | `PLO_PRIVATEMESSAGE` | `s from id`, `rest` = `"type","message"` as a quoted comma list; type is a label such as `"Server Message:"` or empty | shown as a PM | [srv][2.05] (protocol/chat-pm-rc.md#private-messages) |
| 41 | `PLO_STARTMESSAGE` | `rest` = RTF or HTML text | trimmed and stored as `servermessage.rtf` or `servermessage.html`; if it differs from the stored copy it is rewritten and shown in the start-message viewer | [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 47 | `PLO_STAFFGUILDS` | comma text, `"guild",` repeated | stored as the staff-guild list; sent at login | [srv][2.05] (protocol/chat-pm-rc.md#admin-and-staff); [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 75 | `PLO_PROFILE` | repeated `c n` + n bytes (trimmed); field 0 = account | delivered to the open profile window of that player, or the best match in the player list; 2.05 needs at least 10 fields (→ §2.8) | [bin] (version-profiles/plo-layouts-217-231.tsv); [2.05] (protocol/chat-pm-rc.md#profiles) |
| 82 | `PLO_SERVERTEXT` | `rest` = gtokenized list starting with the request's weapon, type and option (GServer-v2 `master`) | the reply to `PLI_REQUESTTEXT` and `PLI_SENDTEXT`; 3.153 raises it to script as `receivetext`; 5.00r7 also feeds the buddy list with it | [srv] (protocol/packet-ids.md#server--client-plo_); [bin] (protocol/v3x-clients.md#server--client-ids-handled); [bin][inf] (protocol/v5x-clients.md#server--client-ids-500r7); [srv] (protocol/gserver-v2-master-handlers.md) |
| 153 | `PLO_SAY2` | `rest` = text; `0xA7` = newline | shown as an NPC sign message; signs use it too | [srv][2.05] (protocol/packet-layouts.md#player-state-server--client); [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 169 | `PLO_UPGRADEURL` | `rest` = URL | stored; with a disconnect, the reconnect button becomes "Upgrade" and opens it | [bin] (protocol/packet-ids.md#server--client-plo_) |
| 171 | `PLO_BIGMAP` | comma text `txt,png,x,y`; at least 4 fields are used; x and y as floats | the big map | [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 172 | `PLO_MINIMAP` | as 171 | the minimap | [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 176 | `PLO_KINGDOMSMODE` | empty | switches the client to Kingdoms mode | [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 177 | `PLO_NEWWORLDMODE` | empty | switches the client to New World mode | [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 178 | `PLO_SERVERWARP` | comma text, at least 4 fields: 0 unused, 1 server name, 2 host, 3 port | see the rules below | [bin][cap] (version-profiles/plo-layouts-217-231.tsv); [cap] (version-profiles/lab-serverwarp178.tsv) |
| 179 | `PLO_RPGWINDOW` | `rest` = text | creates the RPG window on first use and gives it the text | [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 180 | `PLO_STATUSLIST` | `rest` = text | passed to the status-list window if it exists | [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 182 | `PLO_LISTPROCESSES` | empty | the client answers with `PLI_PROCESSLIST` (44); 4.20r8 lists the titles of all open windows | [bin] (version-profiles/plo-layouts-217-231.tsv); [bin] (protocol/v4x-clients.md#server--client-ids) |
| 183 | `PLO_HASPROCESSRUNNING` | `rest` = names | the client answers with `PLI_PROCESSRUNNING` (45): 1 if the string occurs in its own list, else 0 | [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 184 | `PLO_TAKESCREENSHOT` | `rest` = file name | accepted only with a `.png` extension; saves a screenshot under the screenshots folder; sends nothing back | [bin] (version-profiles/plo-layouts-217-231.tsv) |
| 190 | `PLO_SERVERLISTCONNECTED` | no body is read | fires `onServerListerConnect`: the `Login` server has accepted the session (→ §2.3); 4.04r2 and 4.20r8 then send `PLI_SENDTEXT` `GraalEngine,lister,verifybuddies,<loadbuddiesfromserver 0/1>,<CRC-32 of the buddy list, 0 if empty>` unless the scripted player list is on | [bin] (protocol/v4x-clients.md#190-and-the-buddy-check); [bin] (protocol/v5x-clients.md#server--client-ids-500r7) |
| 108 | `PLO_PING` (was `PLO_UNKNOWN108`) | `c sub`, `s value` | ping: subtype 0 makes the client answer with id 162 echoing the value (→ §2.4.9); subtype 1 stores the value on the connection; 4.20r6, 4.20r8, 6.01r1, 6.03r7, taken before the main switch; not 5.x | [bin] (protocol/unknown-ids-2026-11-06.md); [bin] (protocol/v4x-clients.md#server--client-ids) |
| 104 | `PLO_FILEDECRYPTKEY` (was `PLO_UNKNOWN104`; proposed `PLO_FILEKEY`) | `str file`, `c a`, `i5 lo`, `i5 hi`; lo and hi joined little-endian | stores an 8-byte DES key for that lower-cased file name; a `.gpake` package or `.enc` file decrypts with it once 45, 69 or 102 arrives for the file; 3.153 to 6.03r7 | [bin] (protocol/unknown-ids-2026-11-06.md); [bin][lab] (formats/gpak.md) |

Id 178 moves a client to another server. The rules below come from lab runs of 2.31: which fields it uses, what happens when they are wrong, and how the switch is timed [cap] (version-profiles/plo-layouts-217-231.tsv).

| Rule | Builds | Source |
| --- | --- | --- |
| On 178 the client closes the old connection and connects to the host in field 2 and the port in field 3 with a fresh login (new key, same stored credentials), with no listserver step | 2.31 (lab) | [cap] (version-profiles/plo-layouts-217-231.tsv); [cap] (version-profiles/lab-serverwarp178.tsv); [cap] (client-internals/decomp-findings-2026-10-24-b/08-lab-findings-levelchange-24-178.md#c-plo_serverwarp-178) |
| Field 1 of 178 is not needed: a bogus name still connects; a decoy host in field 0 is never contacted | 2.31 (lab) | [cap] (version-profiles/lab-serverwarp178.tsv) |
| With host and port in other positions the client makes no connection, closes the old one and shows "The connection couldn't be established!"; with three fields it does nothing | 2.31 (lab) | [cap] (version-profiles/lab-serverwarp178.tsv) |
| The old connection closes 2 to 3 ms before the new connection's SYN | 2.31 (lab) | [cap] (version-profiles/lab-serverwarp178.tsv) |
| 178 is split by the client's comma-text reader: white space (bytes 1 to 0x20) before an item is skipped; a quoted item ends at its closing quote, two quotes in a row are one quote, and an unclosed quote runs to the end; an unquoted item ends at a comma or a byte of 0x20 or less; a comma at the very end adds no item, an empty item between commas is kept; a NUL ends the text | 2.17.1, 2.22, 2.31 | [bin] (client-internals/decomp-findings-2026-10-25-g/comma-text-rules.tsv) |
| So a server name with a space must be quoted: `x,Main Server,h,1` reads as five items and connects to the host `Server` | 2.17.1, 2.22, 2.31 | [bin] (client-internals/decomp-findings-2026-10-25-g/03-id178-comma-text.md#the-splitter) |
| Item 1 becomes the current server's name, without a two-character type prefix when its second character is a space; 2.31 also puts it in the window caption, alone if it contains "graal" in any case, else after `Graal: `; the name is not used to connect | 2.17.1 to 2.31; caption 2.31 | [bin] (client-internals/decomp-findings-2026-10-25-g/03-id178-comma-text.md#the-connect-routine) |
| Selected normal port use: a nonempty stored port string is converted to a 32-bit integer, passed directly to `htons` and stored as a word in the socket address; no intervening application-level 1-through-65535 check. Generic integer parse/overflow checks are separate; conversion-failure recovery, external networking behavior and runtime acceptance remain open | selected 2.22 (2.2.2.0) | [bin] (client-internals/decomp-findings-2026-10-25-g/03-id178-comma-text.md#selected-222-port-conversion-boundary) |
| A real service's 178 text, item 0 in particular, has never been captured | all | [doc] (client-internals/decomp-findings-2026-10-25-g/04-open-points.md) |
| 182 and 183 are a process scan used as an anti-cheat check (→ §4.10) | 5.00r7 | [bin][inf] (protocol/v5x-clients.md#server--client-ids-500r7) |
| 182 at the end of the login burst makes the packed 6.03r7 exit with an access violation about 13 s after login, before its window opens, every time; without 182 it plays. A Wine run of a dumped 6.03r7 did not crash, so only real Windows shows it; a server should not send 182 to 6.03r7 | 6.03r7 (real Windows 10, lab) | [lab] (live-runs/real-win10-2026-11-18/README.md#client-behaviour-seen) |
| 6.03r7 keeps a "Connecting to …" box over the level until the server has sent 168 and 190; with both in the login burst it closes as soon as the level is in | 6.03r7 (lab) | [lab] (live-runs/real-win10-2026-11-18/README.md#client-behaviour-seen) |

## 2.5.9 Staff and NPC-control messages

The RC ids (50 to 54, 57 to 59, 61 to 67, 70 to 74, 76, 77, 103) and the NC ids (78, 80, 157 to 164, 167, 188, 192) are documented with the staff tools in → §7. Game clients handle a few of them:

| Id | Name | Builds | Use in a game client | Source |
| ---: | --- | --- | --- | --- |
| 67 | `PLO_RC_FILEBROWSER_MESSAGE` | 3.153, 4.x, 5.00r7, 6.x | raised to script as a folder-log event | [bin] (protocol/v3x-clients.md#server--client-ids-handled) |
| 74 | `PLO_RC_CHAT` | 3.153, 4.x, 5.00r7, 6.x | raised to script as an RC-chat event | [bin] (protocol/v3x-clients.md#server--client-ids-handled) |
| 79 | `PLO_NPCSERVERADDR` | none in the notes | two bytes (0, 2), then `host,port` text; 5.x ignores it | [srv] (protocol/packet-ids.md#server--client-plo_) |

## 2.5.10 Other ids

Some ids are defined by the server but handled by no client the notes have read. The table lists them so that their silence is on record, not guessed at [bin] (protocol/unknown-ids-2026-11-06.md).

| Id | Name | Layout | Client action | Source |
| ---: | --- | --- | --- | --- |
| 60 | `PLO_UNKNOWN60` | unmeasured | no game client (1.21 to 6.03r7) or staff client (1999 RCs to RC3, NPC Control) handles it | [bin] (protocol/unknown-ids-2026-11-06.md) |
| 81 | `PLO_UNKNOWN81` | unmeasured | no game or staff client handles it; not an NC id, against the gserver's comment | [bin] (protocol/unknown-ids-2026-11-06.md) |
| 83 | `PLO_UNKNOWN83` | unmeasured | no game or staff client handles it | [bin] (protocol/unknown-ids-2026-11-06.md) |
| 110 | `PLO_UNKNOWN110` | unmeasured | no game or staff client handles it | [bin] (protocol/unknown-ids-2026-11-06.md) |
| 124 | `PLO_RC_UNKNOWN124` (was `PLO_UNKNOWN124`; proposed `PLO_RC_PLAYERFLAGS`) | unmeasured; RC3 reads nothing from the body | RC3 only: prints `received player flags`; no game client and no older RC handles it | [bin] (protocol/unknown-ids-2026-11-06.md) |
| 132 | `PLO_UNKNOWN132` (beta4 gserver: `PLO_WEAPONBYTECODE`) | `str name`, rest = compiled weapon script | installs the script on a weapon the player already holds (otherwise ignored) and caches it; 3.153 to 5.12, gone in 5.24r4 | [bin] (protocol/unknown-ids-2026-11-06.md) |
| 252 | `PLO_SET_ENC_KEY` | sets the AES or RC4 key and IV; above 223, so not sendable as one GCHAR (→ §2.10) | unmeasured | [srv] (protocol/packet-ids.md#server--client-plo_) |
| 253 | `PLO_BUNDLE` | several messages in one (→ §2.10) | unmeasured | [srv] (protocol/packet-ids.md#server--client-plo_) |

The probe proxy confirmed this silence on real clients. PLO 60, 78, 81, 83 and 110 were sent into live loopback sessions with empty, one-byte, text and binary bodies [lab] (protocol/probe-targets-2026-11-18.md#what-the-runs-show).

| Observation | Builds | Source |
| --- | --- | --- |
| Each id is ignored: no reply, no crash, and the next message is read normally | 2.05 rev 2, 2.17.1, 2.22, 2.31, 4.20r8, 5.24r4, 6.03r7 | [lab] (protocol/probe-targets-2026-11-18.md#the-same-probes-on-windows-clients-2026-11-18); [lab] (protocol/probe-targets-2026-11-18.md#older-clients-the-proxy-speaks-gen-3-2026-11-19) |
| A body holding a `00` byte makes the 2.x clients drop every later message in the same frame; this is a framing rule, not a property of these ids (→ §2.1) | 2.05 rev 2 to 2.31 | [lab] (protocol/probe-targets-2026-11-18.md#older-clients-the-proxy-speaks-gen-3-2026-11-19) |

## 2.5.11 Unpacked Windows 6.1.1.3: script-installed handlers

#### Receive and send registration

Windows 6.1.1.3 does not compile its receive switch. Its scripts install the handlers when they run. The rules below say how that table is filled for both directions [bin] (protocol/v6113-plo.md#packet-104).

| Rule | Builds | Source |
| --- | --- | --- |
| Wire id 104 has no compiled receive case. It runs only when a script pair names it, and that pair is not in the image | 6.1.1.3 | [bin] (protocol/v6113-plo.md#packet-104) |
| `setindatahandlers` installs (wire id, handler) pairs into 256 slots. 255 clears, 254 is the script sentinel, 253 and 252 save the wire id, and 0 to 94 select a native function. Index 90 is empty | 6.1.1.3 | [bin] (protocol/v6113-plo.md#incoming-registration) |
| `setoutdatahandlers` fills 256 outgoing ids with all-ones, then copies the script list, at most 256 entries | 6.1.1.3 | [bin] (protocol/v6113-plo.md#outgoing) |

#### The native handler slots

Unpacked 6.1.1.3 does not compile a wire-id to handler map. A script list of numbers is converted to byte pairs and installed; a second script method zeros all 256 wire-id slots. [bin] (protocol/v6113-handlers.md)

Indexes 0 to 94 select a native function, except index 90, which is empty. A handler byte of 95 or more is ignored, apart from the four special pair bytes 252 to 255. [bin] (protocol/v6113-handlers.md)

No default pair list is compiled in. The installer writes nothing when the script list has fewer than two numbers. [bin] (protocol/v6113-handlers.md)

Unpacked 6.0.3.7 has no 95-slot native table. Wire id 104 has no compiled receive case in 6.1.1.3; the only case 104 is a GS2 opcode. [bin] (protocol/v6113-handlers.md)

## 2.5.12 Linux receive switches and compiled-script delivery

#### Linux 4.04r2

Each row below is one finding about the Linux 4.04r2 receive switch, with its exact scope and what it does not prove. Read the Limit column before using a row as a count of what the client accepts [bin] (protocol/linux-404r2-receive-scope.md#explicit-switch-coverage).

| Observation | Exact scope | Limit | Source |
| --- | --- | --- | --- |
| 97 explicit receive cases | Static switch mapping with direct handler edges; logical 100 is already included | Not a complete handled-message count: the selected transport callback remains an indirect-call boundary | [bin] (protocol/linux-404r2-receive-scope.md#transport-and-raw-message-boundary) |
| Transport and raw extent | Selected loop uses a two-byte frame length, mode-dependent body processing and delimiter/announced-extent chunk selection; switch case 100 sets the raw flag and extent | Candidate class/table linkage only; leaf-helper semantics, alternate paths and runtime acceptance remain open | [bin] (protocol/linux-404r2-receive-scope.md#transport-and-raw-message-boundary) |
| Missing switch case | No case in this particular dispatch map | Does not prove rejection of that message | [bin] (protocol/linux-404r2-receive-scope.md#explicit-switch-coverage) |
| Message 131 | Requires a three-byte identifier; a positive decoded identifier selects an object lookup, the prefix is stripped, and remaining bytes reach the script setter, context loader and compiled-segment reader | Static path only; complete identifier encoding, lookup roles and indirect initialization callback not fully established; no network fixture delivered | [bin] (protocol/linux-404r2-receive-scope.md#static-message-131-path) |
| Message 193 | Separate handler decodes a five-byte value, derives a lookup argument through a helper and forwards the value after a successful lookup | Lookup/value-receiving behavior is not established by these selected reads; checksum/cache policy, weapon/class ownership and exact string-field layout remain open | [bin] (protocol/linux-404r2-receive-scope.md#separate-message-193-lookup-path) |
| Other script delivery and cache validation | Messages 140/197 and other weapon/class paths remain under research | The map and message-131 trace do not settle all roles, field layouts or cross-platform compatibility (→ §8.4.1) | [bin] (protocol/linux-404r2-receive-scope.md#static-message-131-path) |

#### Linux 4.20 and 6.x

[bin] The examined splitters pass a zero-extended tag minus 32 to receive entry. After two special arguments, the receiver selects immediate dispatch or mutex/queue machinery; immediate tables use the unmodified argument. The queue branch is not a second established protocol switch. In both 4.20 revisions, 131/193 have distinct paths, 140 takes fallback and 197 is outside the guard. In all three examined 6.x builds, 131/140/197 have handlers and 193 takes fallback. This is exact-path coverage, not universal ID retirement. [bin] (protocol/linux-cross-version-receive.md)

[bin] Two Linux 4.20 rev 8 executables, dated 2007-01-15 (7,868,224 bytes) and 2007-01-17 (7,876,188 bytes), were compared as printable strings. `GSERVL01`, `GLEVNW01`, `GRMAP001`, and `LEVELNAMES` through `LEVELNAMESEND` are present level and gmap literals in both images, with conventional meanings level-file magic, level-file magic, gmap-file magic, and gmap level-name block. Those meanings are the conventional names of the literals. This printable-string compare did not trace a parser in the 2007-01-15 image. The 2007-01-17 image is the Linux 4.20r8 executable already used above. The filtered-string delta is empty. The 7,964 extra bytes are not a new level magic or gmap key on this filter. String equality does not prove handler behaviour, and the byte-count difference does not prove handler behaviour. The 2007-01-15 receive switch was not read, so those case notes are not copied onto it. Login token `G3D22126` stays the catalogued value; this string pass did not re-trace the builder. [bin] (client-internals/linux-420r8-string-floor.md)


[bin] A later selected-body read of the January 17 image establishes exact first-line `GLEVNW01`/`GSERVL01` acceptance, a `BOARD` row-write path with nominal coordinate/run/data guards, and exact gmap `GRMAP001`/key dispatch. GMAP key-line tokenization trims edge space bytes and splits literal ASCII space, not general whitespace. `LEVELNAMES` fields append in row/field order into one shared-holder list without a per-row width clamp. Dimensions are stored before positive guards; strict numeric grammar, overflow/allocation safety, complete row escaping, terrain/rendering and runtime acceptance remain open. These findings do not transfer to January 15. [bin] (client-internals/linux-420r8-string-floor.md)

[bin] The January 17 row parser recognizes quotes only at field start, collapses doubled quotes, conditionally removes a backslash before a member of its dynamic escape set, and emits trailing empty fields. Selected initialization installs backslash/double quote/apostrophe; another initializer installs the BOARD alphabet A–Z, a–z, 0–9, plus/slash. After successful initialization absent later mutation, pairs map to 64 times the first index plus the second. Layer counts normalize to 1–100 with a separate zero-based write check; list mutations may precede a skipped write. New backing arrays have 8,192 bytes, zero-filled for index zero and word-filled with 65,535 for later layers. Startup execution, later mutation, allocation/overflow safety and complete grammar/runtime remain open; these are selected lookup/row rules, not standard CSV/Base64 stream contracts. [bin] (client-internals/linux-420r8-string-floor.md#row-grammar-initialized-alphabets-and-layer-storage)

[bin] In 4.20r6, case 131 checks length before/after an unreviewed helper, derives a positive three-getter identifier, removes three bytes, chooses lookup sources around 1000 and forwards the remainder through a context/program loader to compiled-segment reading. A nonempty remainder also reaches an indirect callback. Gameplay types, callback name/signature, canonical seven-bit validation, helper decryption/decompression, complete field grammars and cache behavior remain unproved. Offline review observes no wire/session/script completion; Which message carries the bytecode was later settled (→ §8.4.1). [bin] (protocol/linux-cross-version-receive.md)

## 2.5.13 Subtype 1 of id 108 on Linux 6.03r7

Linux 6.03r7 (`G3D0511C`), the original executable, on a loopback lab: lobby port 14900, a decrypting proxy on 14803, and the lab gserver on 14802. The proxy inserted S→C 108 (`c sub`, `s value`) and dropped C→S 162, because that lab server counts 162 as an unknown packet and drops the client after the third. A static read says subtype 1 stores its value on the connection (→ §2.5.8). This run asks whether that value changes pinging, keepalive or the connection. [lab] (live-runs/open-issues-2026-11-14/README.md#3-254-sc-108-sub-1-on-603r7)

Subtype 1 was set to 0, then 1, 5, 30 and 300. Each value was followed by 60 s with nothing else, then three subtype-0 pings 5 s apart. A baseline of four subtype-0 pings came first, and 100 s of silence came last. [lab] (live-runs/open-issues-2026-11-14/README.md#3-254-sc-108-sub-1-on-603r7)

| Observation | Result | Source |
| --- | --- | --- |
| subtype-0 ping | answered in 0 to 5 ms with the same value echoed, 19 of 19, before and after every subtype-1 value | [lab] (live-runs/open-issues-2026-11-14/README.md#3-254-sc-108-sub-1-on-603r7) |
| client-originated 162 | the client never sent 162 on its own, whatever subtype 1 said | [lab] (live-runs/open-issues-2026-11-14/README.md#3-254-sc-108-sub-1-on-603r7) |
| other client traffic | id 24 every 5.10 s (5.09 to 5.11 over 120 sends). That gap did not change | [lab] (live-runs/open-issues-2026-11-14/README.md#3-254-sc-108-sub-1-on-603r7) |
| connection | no timeout and no disconnect in 10 minutes, including 60 s without a ping at subtype 1 equal to 1 or to 5 | [lab] (live-runs/open-issues-2026-11-14/README.md#3-254-sc-108-sub-1-on-603r7) |

On this build, in these windows, the subtype-1 value had no visible effect on ping answers, on that 5.1 s traffic, or on staying connected. The run does not show the client enforcing the value as a timeout inside 60 s, at 1 or at 5, whether those numbers are seconds or units of 5 s. The value may be unused, as the static read found, or longer than this test, or read on a path the lab did not trigger. [lab] (live-runs/open-issues-2026-11-14/README.md#3-254-sc-108-sub-1-on-603r7)

Id 168 reads no payload. The existing study records a local-player routine called with flag 1 in 2.05–2.31, and a player-object byte set in 4.20r8, Mac 4.20r6 and 6.03r7; this does not make the exact implementation identical across those builds. "Login done" remains a medium-confidence interpretation. The lab server's send order is not evidence of an official server's meaning. Who reads the stored 108 subtype-1 value outside the ping path on 4.20r8 and 6.03r7 is still unread. [bin][lab] (protocol/unknown-ids-2026-11-06.md#plo-168-logged-in-flag); [bin][lab] (protocol/plo108-168-focus-status.md)

## 2.5.14 Server-side names for ids the clients barely use

The pyReborn library names most of the ids that the client reads leave without a clear purpose. Its names and layouts come from the GServer-v2 source, so they say what the server meant to send, not what a client does; each row gives the server's name and whether it agrees with the client read [srv] (client-internals/pyreborn-study/README.md#the-ids-our-notes-call-unknown).

| Id | Server-side name and meaning | Against the client reads | Source |
| ---: | --- | --- | --- |
| 60, 81, 83 | "unhandled by 5.07 and later" | no client of any age handles them, staff clients included | [srv] (client-internals/pyreborn-study/README.md#the-ids-our-notes-call-unknown) |
| 104 | `FILEDECRYPTKEY`: file name, a key-purpose byte, two `i5` halves of a DES key; purpose 0 for `.gpake`, 1 for `.enc` | same layout; 6.03r7 decrypts a loose `.enc` only when the byte is 1 | [srv] (client-internals/pyreborn-study/README.md#the-ids-our-notes-call-unknown) |
| 108 | `PING`: subtype 0 answered by the pong, subtype 1 stored | same (→ §2.5.13) | [srv] (client-internals/pyreborn-study/README.md#the-ids-our-notes-call-unknown) |
| 109 | `HTTPDOWNLOAD`: modification time, the local name to save as, the URL | `i5` time, `str A`, `str B`; B is fetched over HTTP | [srv] (client-internals/pyreborn-study/README.md#the-ids-our-notes-call-unknown) |
| 124 | an RC-only message that RC3 receives | RC3 logs "received player flags" and reads nothing | [srv] (client-internals/pyreborn-study/README.md#the-ids-our-notes-call-unknown) |
| 132, 133 | `WEAPONBYTECODE`, `CLASSBYTECODE`: name length, name, bytecode | same layout, 3.153 to 5.12; the real client ignores 132 for a weapon the player does not hold | [srv] (client-internals/pyreborn-study/README.md#the-ids-our-notes-call-unknown) |
| 168 | `ONLINEMODE`: an empty login-complete marker | empty; sets a one-shot flag | [srv] (client-internals/pyreborn-study/README.md#the-ids-our-notes-call-unknown) |
| 181 | `PLAYERNOUDP`: player id and a toggle | the flag keeps the player out of peer-to-peer UDP sends | [srv] (client-internals/pyreborn-study/README.md#the-ids-our-notes-call-unknown) |
| 190 | `SERVERLISTCONNECTED`: the listserver link is up | 6.x raises `onServerListerConnect` | [srv] (client-internals/pyreborn-study/README.md#the-ids-our-notes-call-unknown) |
| 193 | `WEAPONHASH`: checksum, name | zlib CRC-32 of the cached weapon script, then the name | [srv] (client-internals/pyreborn-study/README.md#the-ids-our-notes-call-unknown) |
| 194 | `RESETCLIENT`, sent before the weapon list | 4.20r8 clears weapons and classes, 5.00r7 levels and level caches, 6.03r7 more | [srv] (client-internals/pyreborn-study/README.md#the-ids-our-notes-call-unknown) |
| 82 | `SERVERTEXT` | 3.153 raises the `receivetext` event | [srv] (client-internals/pyreborn-study/README.md#the-ids-our-notes-call-unknown) |

