# `ContextReminderStore.swift`

<small>`ProactiveAssistants/ContextReminders/ContextReminderStore.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/ContextReminders/ContextReminderStore.swift)</small>

## struct `ContextReminderObservedContext : Equatable, Sendable`

The frontmost place a context-bound reminder can match: an app window,
optionally clustered into a context bucket when that feature is on.

## struct `ContextReminderKey : Codable, Equatable, Sendable`

### `matches(_ context: ContextReminderObservedContext)`

Prefer a bucket-id match when both sides have one, otherwise fall back
to (bundle id, normalized title). A renamed window in the same bucket
still fires; a different app with the same title does not unless they
share a bucket.

## struct `ContextReminder : Codable, Equatable, Identifiable, Sendable`

## actor `ContextReminderStore`

Owner-scoped JSON persistence for place-bound reminders.

Path: `Application Support/Omi/users/<ownerID>/ContextReminders/context-reminders.json`.
Nothing ever shipped under the abandoned `FirstRun/` segment this was extracted
from, so there is no file to migrate.

### `markDone(id: String, at date: Date = Date())`

### `snooze(id: String, until date: Date)`

### `attachActionItem(id: String, actionItemID: String)`

### `allReminders()`
