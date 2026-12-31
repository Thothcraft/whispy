# `ActionItemModels.swift`

<small>`Rewind/Core/ActionItemModels.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/ActionItemModels.swift)</small>

## struct `ActionItemRecord : Codable, FetchableRecord, PersistableRecord, Identifiable`

Database record for action items/tasks with bidirectional sync support
Stores tasks from both local extraction (screenshots) and backend API

### `hasTag(_ tag: String)`

Check if record has a specific tag

## extension `ActionItemRecord`

### `toActionItem()`

Convert to ActionItem for UI display (simplified)

### `toTaskActionItem()`

Convert to TaskActionItem for UI display (full data)
Uses backendId if available, otherwise generates a local ID

## struct `StagedTaskRecord : Codable, FetchableRecord, PersistableRecord, Identifiable`

Database record for staged tasks awaiting promotion to action_items.
Same schema as ActionItemRecord but without agent fields, stored in "staged_tasks" table.

### `toTaskActionItem()`

Convert to TaskActionItem for UI/API use

## extension `ActionItemRecord : TableDocumented`

## extension `StagedTaskRecord : TableDocumented`

## enum `ActionItemStorageError : LocalizedError`
