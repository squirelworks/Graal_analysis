# Windows carrier identity and the imported v4.20r8 alias

## What the imported report actually records

[doc] The imported report is titled as a Windows v4.20r8 teardown. Its identity
section records a carrier digest and PE file-version resource `4.0.4.2`. Its own
naming-mismatch paragraph says that v4.20r8 came from supplied naming and that no
installer/build manifest or second input reconciled those labels. This caveat
is part of the report, not a new discovery about executed client behavior.

[doc] The editor checked the report's document identity in owner-held records
and reviewed its identity/caveat prose, without executing the imported Python
prototype or opening raw native exports. The separate retained-carrier checkpoint
is researcher-supplied and reports matching identity/resource fields; these
checks do not authenticate a vendor release.

## Keep the provenance fields separate

- Supplied alias: v4.20r8, from the imported folder/executable naming.
- Reported resource version: `4.0.4.2`, a component metadata value.
- Existing research collection label: Windows 4.04r2 for the retained carrier
  identified by the same owner-held digest.
- Archived publisher release label: the selected carrier is now tied to the
  archived Windows **4.04** download; the `r2` suffix is not publisher wording
  in that listing (see the follow-up below).

[file] A completed 2026-11-09 Windows checkpoint reports that the retained carrier has the same identity and PE resource values `4.0.4.2`, `4` and `Graal`. This corroborates the report's bounded resource claim but remains researcher-supplied, not a fresh publisher binary scan. No original release manifest or signature provenance was established. The exact checkpoint identifier and digest remain owner-held.

## Packed carrier and recovered components

[doc] The imported report says that native function bodies were not recovered
from its sole supplied carrier. Its Python prototype explicitly omits actual
GS1/GS2, Torque APIs and other engine behavior. Those prototype results are not
an original-client execution oracle.

The [earlier packed-carrier export](../torque/v4-404r2-exe.md) and the
[later Windows recovery collection](windows-404r2-teardown.md) retain different artifact and
measurement scopes. A label on the original carrier does not relabel a later
reconstructed component, turn a packer export into an engine export, or transfer
another build's runtime behavior.

- [x] ~~Verify the imported document identity and preserve its existing caveat.~~
- [x] ~~Corroborate exact retained carrier hash and reported resource fields.~~ The completed Windows checkpoint supplies that bounded comparison.
- [x] ~~Resolve the selected carrier's archived publisher package provenance.~~ The follow-up binds the retained bytes to the archived Windows 4.04 download, not to the supplied 4.20r8 alias.
- [x] ~~Carry the corroborated identity qualification into the build catalogue and evidence index.~~

This is a completed bounded identity/provenance comparison, not an original-client behavior result.
No client, server, debugger or imported script was launched for its preparation.

## Archived publisher package follow-up

[doc][file] The retained publisher download page captured on 6 May 2006 lists
Windows **4.04**, dated **3 March 2006**, immediately beside the setup download
link. Its displayed file size agrees with the retained payload. More
importantly, a fresh digest of that payload matches the archive capture's
content digest, and its full-byte identity matches the carrier discussed
above. This supplies the previously missing archive-to-payload-to-carrier
chain; it does not rely only on a collection filename.

The publisher listing calls this **4.04**, without `r2`. The executable's
reported `4.0.4.2` resource and the research label `4.04r2` remain separate
metadata/collection fields. The supplied `4.20r8` alias is not authenticated
as a publisher release by this evidence. No other similarly named carrier
or recovered component is relabelled.

This is archive provenance, not a cryptographic publisher signature,
independent authenticity proof of the archive, installation result or runtime
compatibility finding. The check read the retained page/capture records and
rehashes of existing local files; it executed no target and downloaded no
new installer. Owner-held receipt: `WIN404-ARCHIVED-PACKAGE-20261129`.
