# `MemoryModels.swift`

<small>`Rewind/Core/MemoryModels.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/MemoryModels.swift)</small>

## struct `MemoryRecord : Codable, FetchableRecord, PersistableRecord, Identifiable`

Database record for memories with bidirectional sync support
Stores all memories (extracted, insight, focus-tagged) from both local extraction and backend API

### `hasTag(_ tag: String)`

Check if memory has a specific tag

## extension `MemoryRecord`

### `toServerMemory()`

Convert to ServerMemory for UI display
Uses backendId if available, otherwise generates a local ID for unsynced memories

## extension `ServerMemory`

### `hidingLifecycleExposure()`

Return a display copy that hides canonical lifecycle state for legacy or
not-yet-confirmed users. The persisted cache may briefly contain stale
explicit tiers from earlier builds; UI must not render those until the
current server response confirms canonical lifecycle support.

## extension `MemoryRecord : TableDocumented`

## enum `MemoryStorageError : LocalizedError`
