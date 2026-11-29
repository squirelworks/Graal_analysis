# Hiding under a carried object, and the glove (2.05)

Date: 2026-10-29. Read from the 2.05 rev 2 client; tile lists from the 2.22 install's `arrays.dat`. **[2.05]** unless tagged. No addresses or decompiler text. Key slots are graalconfig's: D is the item key, S attack, A action.

## Hiding (mode 14)

* **D while carrying** a bush, a light stone, a black stone or an NPC hides the player under it. The carry sprites that allow it are 261 (bush), 263 (light stone) and 239 (black stone). A pot (265) or a sign (267): D does nothing.
* **D again**, or **A**, comes out: the player goes back to carrying (`carrystill`). Out from under a bush (not an NPC) the client starts break effect 0 (the leaves) at `(x + 0.5, y + 1)`.
* **S** throws, from hiding too.
* **Poses.** `hiddenstill` standing, `hidden` walking. The walk routine applies a factor of 0.2 while hidden, the speed: 0.1 tile per tick, seen live. **[live]**
* **Hits.** The hit gate refuses hits on a hidden player unless a player byte that was not traced is set.
* **Wire.** `hiddenstill` is animation step 24, sprite 18 (as `carrystill`); `hidden` is steps 25 to 28, sprites 19, 20, 19, 18. STATUS gets bit 0x02. The carry sprite prop does not change.
* Seen live (2026-10-30, `player-mannerisms-live.md`): stopping while hidden shows `hiddenstill`, and walking hidden is 0.1 tile per tick (the 0.2 factor is the speed).

## Glove power and the lift table

* The lift routine reads the tile at the A key's facing point and tries the first **glove + 2** entries of `arrays.dat` array 11 (lift tiles; array 12 holds what each leaves behind). All four tiles must match.
* Array 11 in the 2.22 file: bush 2/3/18/19, sign 512/513/528/529, **pot** 684/685/700/701, light stone 34/35/50/51, black stone 990/991/1006/1007. The carry sprites in the same order are 261, 267, 265, 263, 239.
* Every player starts at **glove 1** (bush, sign, pot). The `glove1` item raises the power to at least 2 (adds the light stone), `glove2` to at least 3 (the black stone). GServer agrees: its default account has `GLOVEP 1` and its glove items set 2 and 3. **[srv]**
* Online the power is player prop 6 (GLOVEPOWER).
* An NPC is lifted only when its script set `canbecarried` (command 41, cleared by 42), at the same point and with no glove check. It leaves the level's NPC list and is carried. No packet goes out for it.

## Selected prior-evidence follow-ups

The original carry-pose question is answered for the selected **2.05 rev 2**
[live/video study](player-mannerisms-live.md#lifting-carrying-hiding-and-throwing-live):
walking uses `carry`, stopping uses `carrystill`, and the object appears above
the head. The observed bush-hiding scene draws only the bush at the player's
position. These are qualitative prior observations, not exact pixel offsets,
a complete draw-order implementation or a new runtime run. **[live][video]**

The online glove-power identification above is player property 6, encoded as
one GCHAR in the [player-property table](../protocol/player-props.md#plprop-player).
The prior [E316 2.05 rev 2 lab](../protocol/lab-appe-hosta-2026-11-20.md#glove-power-on-205-e316)
sets that property to 0, 1, 2 and 3 and observes the corresponding lift steps.
This answers the selected wire-field question; it does not establish a
universal server default, the full accepted range or other-build equivalence.
No new capture or native read is added by this reconciliation. **[bin][lab]**
