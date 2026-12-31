# `TaskChatMessageStorage.swift`

<small>`Rewind/Core/TaskChatMessageStorage.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/TaskChatMessageStorage.swift)</small>

## struct `TaskChatMessageRecord : Codable, FetchableRecord, TableRecord, Identifiable`

Database record for task sidebar chat messages with embedding support and backend sync fields.
`taskId` is a compatibility column name: canonical rows use the durable
workstream ID as their conversation key until Ticket 14 removes the legacy schema.

### `toChatMessage()`

Convert back to a ChatMessage for UI display

## struct `TaskChatLegacyCompatibilityMetadata : Equatable`

## struct `TaskChatLegacyMessageCursor : Equatable`

## struct `TaskChatLegacyMessagePage`

## actor `TaskChatMessageStorage`

Actor-based storage for task chat messages with local-first persistence

### `invalidateCache()`

## extension `TaskChatMessageRecord : TableDocumented`

## enum `TaskChatMessageStorageError : LocalizedError`
