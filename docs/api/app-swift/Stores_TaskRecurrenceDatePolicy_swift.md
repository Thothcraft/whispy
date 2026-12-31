# `TaskRecurrenceDatePolicy.swift`

<small>`Stores/TaskRecurrenceDatePolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Stores/TaskRecurrenceDatePolicy.swift)</small>

## enum `TaskRecurrenceDatePolicy`

Completion-driven recurrence date arithmetic, independent of task storage.

Preserve sequential calendar addition: a month-end clamp or a daylight
saving adjustment becomes the input to the following occurrence. Jumping
several periods directly from the original date is not equivalent.

### `advance(_ date: Date, component: Calendar.Component, value: Int)`

### `nextOccurrence(after date: Date)`
