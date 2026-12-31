# `TaskAgentStatusRegistry.swift`

<small>`ProactiveAssistants/Assistants/TaskAgent/TaskAgentStatusRegistry.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/TaskAgent/TaskAgentStatusRegistry.swift)</small>

## class `TaskAgentStatusRegistry`

### `registerTask(taskId: String, title: String?)`

### `markRunning(taskId: String, title: String? = nil, statusText: String = "Responding…")`

### `updateStatus(taskId: String, statusText: String?)`

### `markCompleted(taskId: String)`

### `markFailed(taskId: String, error: String)`

### `markStopped(taskId: String)`

### `reset()`

### `snapshotJSON()`

### `combinedSnapshotJSON()`

### `voiceSummary()`

### `combinedSummary()`

## enum `Status : String`

## struct `Snapshot : Encodable`

## struct `CombinedSnapshot : Encodable`
