# `UnsyncedTaskCreateProjection.swift`

<small>`Stores/UnsyncedTaskCreateProjection.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Stores/UnsyncedTaskCreateProjection.swift)</small>

## struct `UnsyncedTaskCreateProjection`

The latest local task values admitted by the existing generic task-create
endpoint. Local execution state and server-owned identity never become a
new task's authority when recovering an unsynced row.

## enum `ProjectionError : LocalizedError, Equatable`
