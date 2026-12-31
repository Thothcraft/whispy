# `SettingsContentView+Rewind.swift`

<small>`MainWindow/Pages/Settings/Sections/SettingsContentView+Rewind.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/Settings/Sections/SettingsContentView+Rewind.swift)</small>

## enum `RewindStorageSummaryState : Equatable`

What the Rewind storage card should say.

`RewindIndexer.getStats()` returns `nil` both before it has run and when the
Rewind database fails to open, so the card could not tell "not read yet"
from "could not be read" — a Rewind store that never opens left it reading
"Loading..." with no end and no way to retry. Resolving the caption from the
stats *and* whether a read has completed is what separates the two.

## struct `RewindStorageSummary : View`

The storage card's contents. It owns whether a read has completed — the
parent's `rewindStats` alone cannot express that — and writes the result
back through the binding so there is still one stats value on the pane.

## extension `SettingsContentView`

### `loadMeetingNoteScreenshotsSetting()`

Read-on-appear for the account-level gate (`GET v1/screen-frame-egress/settings`, contract
§6). `meetingNoteScreenshotsEnabled`'s `@AppStorage` default is the offline cache this toggle
(and `MeetingNoteScreenshotsFeature.isEnabled`) reads synchronously, so this call only ever
reconciles that cache with the account's real value — e.g. after the setting changed on
another device, or after a reinstall wiped the local mirror. It never blocks the toggle: on
failure the cache is simply left as it was.

### `updateMeetingNoteScreenshotsSetting(enabled: Bool)`

Write-on-change for the same account-level gate (`PATCH v1/screen-frame-egress/settings`).

Every other settings writer in this app (`updateDailySummarySettings`, `updateLanguage`,
`updatePrivateCloudSync`, …, in `SettingsContentView+SettingsUpdates.swift`) fires the PATCH
and only logs a failure, leaving the toggle exactly where the user left it. That is fine when
the toggle is just a cached mirror of a server value the UI re-reads next time. This one is
different: `MeetingNoteScreenshotsFeature.isEnabled` reads the *local* `UserDefaults` mirror
synchronously as the actual feature gate, so a write that silently failed would leave the
screenshot pipeline running (or stopped) here while the account — and every other device, and
the web surface reading the same setting — disagreed. Nothing else in this file guards a
settings write against that, so this one reverts the toggle to its last-known-good value
instead of leaving that lie on screen.
