# `SiriIndexer.swift`

<small>`SiriIntegration/SiriIndexer.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/SiriIntegration/SiriIndexer.swift)</small>

## extension `CSSearchableIndex : @unchecked @retroactive Sendable`

## enum `SiriMemoryIndexRepresentation : Sendable, Equatable`

A memory returned by `.notes.createNote` is also a Notes schema entity.

## class `SiriIndexWipeJournal : @unchecked Sendable`

Persist the old owner before a destructive Spotlight operation. A failed
deletion remains a hard indexing fence across app restarts and toggles.

### `retry(using deletion: @Sendable (String) async throws -> Void)`

## actor `SiriIndexer`

### `preferenceOrOwnerChanged()`

### `wipe()`

### `deleteConversation(id: String, expectedOwner: String)`

### `deleteConversations(ids: [String], expectedOwner: String)`

### `deleteMemory(id: String, expectedOwner: String)`

### `deleteMemories(ids: [String], expectedOwner: String)`

### `deleteTask(id: String, expectedOwner: String)`

### `deleteTasks(ids: [String], expectedOwner: String)`

### `reindexConversations(ids: [String], expectedOwner: String)`

### `reindexMemories(ids: [String], expectedOwner: String)`

### `reindexTasks(ids: [String], expectedOwner: String)`

### `rebuild(now: Date = Date())`

## struct `MemoryProjection`

## enum `SiriIndexOwnerFence`

## extension `Array`
