# Staff membership, admission and list exposure in the pinned fork

## Scope

This is a selected source comparison in the GPL reference fork at
`0cf8f83d0ac658299abb4a9c93dab99cca805f37`, following the
[99-key reference](versioned-server-options-reference-2026-11-22.md).
It does not establish historical official-server behavior or an executed login
result. The inventory denominator is unchanged. **[srv]**

## Membership updates are distinct from admission

`Server::prepareSettings` registers the optional staff-list cache before settings
are loaded. `Settings::set` replaces the key's values and posts the corresponding
update event; the tracked callback reads the replacement value.
`Settings::clear` clears the map and posts updates. Consequently this selected
implementation refreshes membership through these explicit set/clear paths
without a process restart. This is source control flow, not a measurement or
guarantee of every file reload. **[srv]**
([registration](https://github.com/squirelworks/seihai-gserver-v2/blob/0cf8f83d0ac658299abb4a9c93dab99cca805f37/server/src/Server.cpp#L635),
[settings and tracking](https://github.com/squirelworks/seihai-gserver-v2/blob/0cf8f83d0ac658299abb4a9c93dab99cca805f37/server/include/utilities/Settings.h))

File loading has a separate change detector. It marks newly encountered values
and wholly removed keys, rather than comparing the complete old and new value
sequences. In the selected source, removing one repeated staff assignment while
another assignment for that key remains need not post an update: each retained
value can already exist in the old set, while the key still exists in the new
map. Thus this comparison does not establish that every file edit refreshes the
cached membership. This conditional stale-cache path has not been executed here.
**[srv]**
([file change detection](https://github.com/squirelworks/seihai-gserver-v2/blob/0cf8f83d0ac658299abb4a9c93dab99cca805f37/server/src/utilities/Settings.cpp#L59))

`Server::isStaff` returns false for an absent list and compares account names
case-insensitively against its entries. The common player's nonvirtual
`isStaff` delegates to that predicate; membership is not inferred from a
displayed guild. This does not imply that arbitrary surrounding whitespace in
an account-list entry is normalized. **[srv]**
([predicate](https://github.com/squirelworks/seihai-gserver-v2/blob/0cf8f83d0ac658299abb4a9c93dab99cca805f37/server/src/Server.cpp#L1868),
[delegation](https://github.com/squirelworks/seihai-gserver-v2/blob/0cf8f83d0ac658299abb4a9c93dab99cca805f37/server/src/player/Player.cpp#L985))

The selected common login sequence first loads the account and applies its
preceding ban checks. The RC/NC branch then requires both staff membership and
an allowed administrative address. The separate client branch rejects a
nonstaff account when `onlystaff` reads true, with false as its missing or
unparseable Boolean fallback. The later account-specific administrative-address
restriction is another check: passing staff membership is not a blanket grant
of admission. These are selected branch conditions, not a complete authentication
or failure-path audit. **[srv]**
([admission sequence](https://github.com/squirelworks/seihai-gserver-v2/blob/0cf8f83d0ac658299abb4a9c93dab99cca805f37/server/src/player/Player.cpp#L800))

## List exposure and guild display are separate consumers

`ServerList::serverHQLevel` gives `onlystaff` precedence: true returns zero
before the `graal3d` branch or configured HQ level. Otherwise `graal3d`
selects four, and the remaining path reads the administrative HQ level with
fallback one. This selects a value sent to the listserver; it is not the
client-login predicate itself. **[srv]**
([selection](https://github.com/squirelworks/seihai-gserver-v2/blob/0cf8f83d0ac658299abb4a9c93dab99cca805f37/server/src/ServerList.cpp#L477))

The settings loader requests a fresh HQ send only when the server is running.
The administrative-settings loader also requests an HQ send. A cache update
event alone therefore should not be described as an independently verified
network advertisement. No listserver was contacted for this comparison. **[srv]**
([reload callers](https://github.com/squirelworks/seihai-gserver-v2/blob/0cf8f83d0ac658299abb4a9c93dab99cca805f37/server/src/Server.cpp#L704))

Client and RC login serialize `staffguilds` as a trimmed comma-split display
list. Those selected consumers do not add guild members to the account-name
staff predicate. A matching player-list grouping is not proof of authorization.
**[srv]**
([client](https://github.com/squirelworks/seihai-gserver-v2/blob/0cf8f83d0ac658299abb4a9c93dab99cca805f37/server/src/player/PlayerClient.cpp#L554),
[RC](https://github.com/squirelworks/seihai-gserver-v2/blob/0cf8f83d0ac658299abb4a9c93dab99cca805f37/server/src/player/PlayerRC.cpp#L262))

## Remaining acceptance

- [ ] Execute an isolated, source-bound cache-update and HQ-selection diagnostic.
- [ ] Measure repeated-key removal through the actual file loader and membership cache.
- [ ] Establish original-server agreement separately from this reference fork.
- [ ] Resolve `limitfreeplayers2` beyond the existing bounded literal-search
  classification; generic storage or dynamic access is not disproved.
- [ ] Complete the wider G067 inventory and runtime questions.

G067 remains partial. No full login, wire-advertisement, historical default or
global missing-reader claim follows from this subset. **[srv][inf]**
