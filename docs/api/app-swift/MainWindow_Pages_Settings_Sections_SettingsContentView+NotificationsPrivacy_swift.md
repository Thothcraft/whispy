# `SettingsContentView+NotificationsPrivacy.swift`

<small>`MainWindow/Pages/Settings/Sections/SettingsContentView+NotificationsPrivacy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/Settings/Sections/SettingsContentView+NotificationsPrivacy.swift)</small>

## extension `SettingsContentView`

### `syncNotificationTogglesFromAssistantSettings()`

Re-reads the assistant notification toggles from their stores. A sync that agrees with the
pane assigns nothing, so the common case does not re-enter the `onChange` handlers above; a
sync that corrects the pane does, and the resulting partial update restates the value the
server just supplied, which is idempotent.

## extension `SettingsContentView`

### `applyNotificationSnooze(_ duration: TimeInterval)`

### `refreshNotificationSnoozeState(now: Date = Date())`
