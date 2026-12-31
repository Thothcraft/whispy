# `ContextReminderCoordinator.swift`

<small>`ProactiveAssistants/ContextReminders/ContextReminderCoordinator.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/ContextReminders/ContextReminderCoordinator.swift)</small>

## class `ContextReminderCoordinator`

### `start()`

### `observe(_ context: ContextReminderObservedContext)`

### `markDone(reminderID: String, completion: (@MainActor (Bool) -> Void)? = nil)`

Reports whether the store mutation succeeded so a persistent card can
re-enable its buttons instead of staying disabled on failure.

### `snoozeUntilTomorrow(reminderID: String, completion: (@MainActor (Bool) -> Void)? = nil)`

### `resetForOwnerChange()`

## struct `FrontmostSnapshot : @unchecked Sendable`

The (app, title) pair captured synchronously when a context switch began,
before any assistant's awaited work could make it stale.
