# Extra gates on a hit, and open points

## Gates
Beyond the swing sprite (S 6..10), the reach box, the victim's state (not dead, not in hurt mode, not swimming) and AP not 100, the client's shared hit-judging routine also requires:
- the current level has not run the script command `noplayerkilling` (a per-level flag, cleared when a level is created; the client prints the text `nopkzone` when its own attack is refused by it);
- the attacker has not already been judged in the current second of the day: the routine keeps a per-attacker last-second stamp and drops a second judgement in the same second. The stamp is set before the guild and box tests;
- the attacker's `(tag)` is not in the victim's nickname: the attacker's nickname is searched for its first `(`, then the first `)` after it with at least one character between them, and that bracketed text is searched in the victim's nickname (case-sensitive, anywhere). Nicknames are kept obfuscated in memory;
- (swing path) the attacker's STATUS has neither bit 0x02 (hidden) nor bit 0x20, and the attacker is not in the kick animation (2.05 by animation name; 2.17.1 and later by an object id of 3).
The hurt packet (40) handler checks the no-kill level flag, a per-player field that must be equal for attacker and victim, the 10-tile range, and caps the power at one heart.

## Level flags seen
- `noplayerkilling` (script command) sets the no-kill flag.
- `sparringzone` (NPC script command) sets a second level flag that lets a player in the editor or paused state be hurt; the "can be hurt" check is: not in hurt mode, not dead, not swimming, hearts above 0, and (normal play or that flag).

## Open
See open-questions.tsv. Main ones: the per-player field in the hurt-packet path; bit 0x20's meaning; the remaining exact sword-argument/fallback comparisons (see the follow-up below); which other callers (bombs, arrows, baddies) use the hurt routine with which power; remaining hurt-packet cases beyond the selected guild/lab follow-up below; the gmap list's order and the timing of its update against the entry save; the end-of-respawn save; remaining entry-rule questions beyond the selected E315 test-build answer; remaining lab confirmation beyond the selected cases below.

## Existing sword-direction follow-up

The original vector-unread question is answered at the general-direction level
by the later [static knockback study](../decomp-findings-2026-10-25-k/01-knockback-and-packet-hits.md#knockback-of-a-hit),
which describes sword knockback from attacker toward victim for its selected
2.05 rev 2, 2.17.1, 2.22 and 2.31 comparison. This is prior published evidence,
not a new native read or sword-specific lab result.

The [earlier-build comparison](../combat-200-204.md#the-same-in-every-build-200-to-205-rev-2)
retains the detailed sword-call arguments only for 2.00 and 2.02. Exact
centre/point arguments, halving and zero-vector fallback must not be transferred
across build groups without a separate binding. Those comparisons and
sword-specific runtime confirmation remain open; the touch-NPC lab is separate.

## Existing hurt-message lab follow-up

The original guild question is answered for selected **2.05 rev 2 packet 40**
by the prior E310 lab.
E310 confirmed the selected guild gate and distinguished packet and sword
timing behavior in the tested build. This bounded result does not establish
equivalent behavior in other revisions. **[lab]**

The older statement that nothing was seen on a wire is also superseded by the
prior [2.22 packet-40 controls](../lab-captures-2026-10-25/01-damage-chest-respawn-weapons.md#b-packet-40-hurt-player-real-client-as-victim-settled-for-the-cases-below)
and their [distance addendum](../lab-captures-2026-10-25/01-damage-chest-respawn-weapons.md#bc-addendum-fresh-runs-2310-2330-jst-packet-40-distance-gate).
Those selected cases cover known attackers, power caps, directional knockback,
clean-packet distance boundaries and selected rejected trailing forms. They
are not exhaustive malformed-input or real-NPC identity tests. **[lab]**

This reconciliation adds no lab run or native read. Untested shared gates,
packet 46 runtime cases, other revisions, NPC lifecycle and wider-build
equivalence remain open. Static gate descriptions must not all be relabelled
as lab-validated merely because selected packet-40 controls exist.
