# Chat warp options and message routing in the pinned fork

## Scope

This selected source read uses the public GPL reference fork at
`0cf8f83d0ac658299abb4a9c93dab99cca805f37`. The
[99-key reference](versioned-server-options-reference-2026-11-22.md) already
identifies `warpto`, `warptoforall` and `ignorewarpto` as direct readers. This
follow-up traces their ordering and the caller's message route, without adding
keys or claiming historical official-server or executed behavior. **[srv]**

## Recognizing a command is not discarding its chat

The chat handler tokenizes the supplied message and starts with its processed
result false. For a `warpto` command, `ignorewarpto` reads with fallback false.
When true, the handler returns false before marking the command processed.
Thus this setting skips this built-in command; it does not itself prove that
the message is dropped or invisible. **[srv]**
([handler entry](https://github.com/squirelworks/seihai-gserver-v2/blob/0cf8f83d0ac658299abb4a9c93dab99cca805f37/server/src/player/PlayerClient.cpp#L696),
[option read](https://github.com/squirelworks/seihai-gserver-v2/blob/0cf8f83d0ac658299abb4a9c93dab99cca805f37/server/src/player/PlayerClient.cpp#L955))

The selected message-property caller first ignores unchanged messages and
applies its length limit. For a client player, an unprocessed message reaches
an ordinary `PLAYERCHATS` event-queue request and the chat word filter. The
queue call does not synchronously execute its body here. Actual script handling, network delivery and
visible chat remain separate questions. **[srv]**
([message-property caller](https://github.com/squirelworks/seihai-gserver-v2/blob/0cf8f83d0ac658299abb4a9c93dab99cca805f37/server/src/player/PlayerProps.cpp#L427))

## The other two options have different roles

After the ignore check, the handler marks the command processed and reads
`warptoforall` with fallback false and `warpto` with fallback true. The selected
disabled-command condition is specifically staff membership together with
`warpto` false and `warptoforall` false. It returns a replacement chat message.
This condition is not a universal switch around every warp operation. **[srv]**
([ordered gates](https://github.com/squirelworks/seihai-gserver-v2/blob/0cf8f83d0ac658299abb4a9c93dab99cca805f37/server/src/player/PlayerClient.cpp#L960))

The player-name form checks its dedicated account right or `warptoforall`,
then requires a found player with a level before passing that level and global
position to the warp call. The location forms check a different account right
or `warptoforall`. Coordinates without a level use the server-set property
path; coordinates with a level call the level-name/local-position warp path.
These are distinct selected consumers, not proof that either option governs
all script, RC, property or internal repositioning routes. **[srv]**
([destination branches](https://github.com/squirelworks/seihai-gserver-v2/blob/0cf8f83d0ac658299abb4a9c93dab99cca805f37/server/src/player/PlayerClient.cpp#L973))

## Remaining acceptance

- [x] Trace the selected option ordering, destination branches and message caller.
- [ ] Establish complete warp/callee behavior, numeric conversion and coordinate
  rules separately; no input probes or boundary experiments were added.
- [ ] Measure runtime configuration, script/event delivery and visible output.
- [ ] Establish original-server agreement and the wider G067 option inventory.

No server or client was run and no production policy was changed. The settings
are documented as implemented source behavior; other-build and original/runtime
agreement remain open. G067 remains partial. **[srv]**
