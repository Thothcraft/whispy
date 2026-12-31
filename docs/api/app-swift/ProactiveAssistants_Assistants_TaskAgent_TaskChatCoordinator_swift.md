# `TaskChatCoordinator.swift`

<small>`ProactiveAssistants/Assistants/TaskAgent/TaskChatCoordinator.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/TaskAgent/TaskChatCoordinator.swift)</small>

## class `TaskChatCoordinator : ObservableObject`

### `resetOwnerProjection()`

Synchronous owner teardown delivered while the exclusive effective-owner
transition is still held. Suspended work keeps the previous generation,
so it cannot repopulate any task, status, transcript, or detail map.

### `openChat(for task: TaskActionItem)`

Explicit user action behind “Work on this with Omi”. An unlinked task is
allowed to create its durable workstream only through this method.

### `openExistingThread(for task: TaskActionItem)`

### `existingThreadTask(workstreamID: String, preferredTaskID: String? = nil)`

### `switchToTask(_ task: TaskActionItem)`

### `refreshActiveThread()`

### `closeChat()`

### `markAsRead(_ taskId: String)`

### `ingestTaskMappings(_ tasks: [TaskActionItem])`

Feeds canonical task/workstream links from the list projection into the
coordinator before any thread is opened, then restores kernel run status.

### `purgeState(for taskId: String)`

### `registerAutomationActions()`

## struct `OwnerProjectionSnapshot : Equatable`

## struct `PolicyResponse : Decodable`

## struct `Policy : Decodable`

## enum `TaskThreadError : LocalizedError`
