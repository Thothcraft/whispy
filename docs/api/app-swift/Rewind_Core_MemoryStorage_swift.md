# `MemoryStorage.swift`

<small>`Rewind/Core/MemoryStorage.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/MemoryStorage.swift)</small>

## enum `MemoryIdentity : Equatable`

Identity of a memory surfaced to the UI: either a backend ID, or the
`local_<rowid>` placeholder minted by `MemoryRecord.toServerMemory()` for a
local-only row. Mutations must resolve both forms: filtering a local ID by
`backendId` silently misses rows whose backend sync failed or is pending.

## enum `MemoryRecordReadScope : Sendable`

Selects which provenance class may participate in a local-memory read.

This is intentionally separate from ``MemoryLayer``: legacy compatibility
rows and unsynced local captures are not product-memory tiers.

## actor `MemoryStorage`

Actor-based storage manager for memories with bidirectional sync
Provides local-first caching for fast startup and background sync with backend

### `invalidateCache()`

Invalidate cached DB queue (called on user switch / sign-out)

### `ensureInitialized()`

Ensure database is initialized before use

### `getMemories(backendIds: [String])`

Fetch specific memories by their backend id.

Deliberately unfiltered by tier, device scope, or dismissal: the caller
already knows exactly which memories it wants because something else
(a knowledge-graph edge, a citation) named them. Applying the list's
browsing filters here would silently drop cited evidence and make it look
like the memory does not exist.

### `getUnreadTipsCount()`

Get count of unread tips from SQLite

### `getMemory(id: Int64)`

Get a memory by local ID

### `getMemoryByBackendId(_ backendId: String)`

Get a memory by backend ID

### `syncServerMemory(_ memory: ServerMemory)`

### `syncServerMemories(_ memories: [ServerMemory])`

### `insertLocalMemory(_ record: MemoryRecord)`

### `markSynced(id: Int64, backendId: String)`

Mark a local memory as synced with backend ID

### `getUnsyncedMemories()`

Get memories that haven't been synced to backend yet

### `updateReadStatus(id: Int64, isRead: Bool)`

Update memory read status

### `updateDismissedStatus(id: Int64, isDismissed: Bool)`

Update memory dismissed status

### `markAllAsRead(scope: MemoryLayerScope)`

Mark memories as read within a tier scope.

### `deleteMemory(id: Int64)`

Soft delete a memory

### `softDeleteMemoriesByConversationId(_ conversationId: String)`

### `deleteMemoryByBackendId(_ backendId: String)`

Soft delete a memory by backend ID

### `restoreMemory(surfacedId: String)`

Restore a soft-deleted memory addressed by either a backend ID or a
surfaced `local_<rowid>` placeholder. Used by undo/delete-failure paths;
callers must requery the active tier scope instead of appending directly
to UI arrays.

### `restoreMemoryByBackendId(_ backendId: String)`

Restore a soft-deleted memory by backend ID. Kept for existing callers;
surfaced local IDs are resolved by `restoreMemory(surfacedId:)` as well.

### `deleteAllMemories(scope: MemoryLayerScope)`

Soft delete memories within a tier scope.

### `updateContentByBackendId(_ backendId: String, content: String)`

Update content by backend ID

### `updateVisibilityByBackendId(_ backendId: String, visibility: String)`

Update visibility by backend ID

### `updateVisibility(scope: MemoryLayerScope, visibility: String)`

Update visibility for memories within a tier scope.

### `updateReadStatusByBackendId(_ backendId: String, isRead: Bool)`

Update read status by backend ID

### `getStats() async throws -> (total: Int, synced: Int, unsynced: Int, unread: Int)`

Get memory storage statistics

### `cleanupOldDismissedMemories(olderThan date: Date)`

Permanently delete old dismissed memories
