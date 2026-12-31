# `SettingsContentView+Assistants.swift`

<small>`MainWindow/Pages/Settings/Sections/SettingsContentView+Assistants.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/Settings/Sections/SettingsContentView+Assistants.swift)</small>

## extension `SettingsContentView`

### `syncAssistantControlsFromSettings()`

Re-reads every assistant control from the store that owns it.

These cards are seeded from their singletons once, in `SettingsContentView.init`. Opening
Settings then runs `loadBackendSettings()`, which awaits `SettingsSyncManager.syncFromServer()`
— server-authoritative by design, and it rewrites exactly those singletons underneath the pane.
Nothing told the pane, so the switches, sliders and app lists kept painting the pre-sync values
until the next relaunch: a per-device answer to a per-account question. The sync manager already
announces itself with `.assistantSettingsDidSyncFromServer`; `advancedSection` subscribes, and
this is what it runs. Same shape as
`syncNotificationTogglesFromAssistantSettings()` in `SettingsContentView+NotificationsPrivacy`.

A sync that agrees with the pane assigns nothing, so the common case does not re-enter the
`onChange` handlers above. A sync that corrects the pane does, and each handler then writes the
value the server just supplied back to the same singleton — a no-op write whose partial update
restates the server's own value, and whose telemetry sees no change to report.

## struct `AssistantControlValues : Equatable`

Everything the three assistant cards and the analysis throttle paint, read from the stores that
own them.

Naming the projection separately is what lets the account-sync path be asserted without standing
up a SwiftUI host: a test can apply a server snapshot through `SettingsSyncManager` and compare
this against it. It is deliberately only the settings `SettingsSyncManager.applyRemoteSettings`
can rewrite — the task agent's chat toggle and working directory are local to this Mac and are
not the account's to correct.

## enum `FileRescanState : Equatable`

What the Rescan Files row is allowed to claim, and the sentence it shows for it.

The row used to promise it would "update your AI profile", then post a notification whose only
listener runs `FileIndexerService.backgroundRescan()` — an incremental re-index of file
*metadata* that never touches the profile. (Regenerating the profile is the Advanced page's own
separate button.) It also gave no sign it had done anything: press Rescan, and every pixel on
the row stayed exactly as it was, whether the scan ran, finished, or never started. Claim and
evidence live here together so neither can drift without the other.

## struct `RescanFilesRow : View`

Settings ▸ Advanced ▸ Troubleshooting ▸ Rescan Files.

A view of its own because the progress it now reports is per-row transient state, and
`SettingsContentView` is one struct shared by every settings section — its stored properties are
the wrong place for a flag that only this row can be in.
