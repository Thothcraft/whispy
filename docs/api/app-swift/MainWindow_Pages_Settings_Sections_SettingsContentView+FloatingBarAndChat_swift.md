# `SettingsContentView+FloatingBarAndChat.swift`

<small>`MainWindow/Pages/Settings/Sections/SettingsContentView+FloatingBarAndChat.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/Settings/Sections/SettingsContentView+FloatingBarAndChat.swift)</small>

## extension `SettingsContentView`

### `rediscoverAIChatConfig()`

Re-scan CLAUDE.md and skills from disk, then republish them into the cards.

`refreshAIChatConfig()` copies `ChatProvider`'s already-discovered snapshot, so on its own it
cannot see a skill added to `~/.claude/skills` since launch, nor a workspace chosen a moment
ago. Refresh and the workspace picker both *looked* like a rescan and were a re-read of the
same stale answer.

### `refreshAIChatConfig()`

### `loadDisabledSkills()`

### `saveDisabledSkills()`

## struct `UserStats`
