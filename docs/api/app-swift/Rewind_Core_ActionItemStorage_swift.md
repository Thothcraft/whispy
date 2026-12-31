# `ActionItemStorage.swift`

<small>`Rewind/Core/ActionItemStorage.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/ActionItemStorage.swift)</small>

## enum `ActionItemTaskIdentity : Equatable`

Identity of a task id surfaced to the UI: either a backend id, or
"local_<rowid>" minted by `ActionItemRecord.toTaskActionItem()` for a row
that has not synced to the backend yet (offline creation, failed create
POST). Every storage or API path that receives a surfaced id must resolve
both forms — filtering only on the `backendId` column silently no-ops (or
throws `recordNotFound`) for unsynced rows.

## actor `ActionItemStorage`

Actor-based storage manager for action items/tasks with bidirectional sync
Provides local-first caching for fast startup and background sync with backend

### `invalidateCache()`

Invalidate cached DB queue (called on user switch / sign-out)

### `ensureInitialized()`

Ensure database is initialized before use

### `getAllLocalActionItems(includeDeleted: Bool = false)`

Get every non-deleted action item from the local cache. Reorder persistence
must use this complete set rather than a rendered page, search result, or
filtered subset so hidden rows keep their unique position in a category.

### `actionItemExists(description: String)`

Check if a non-deleted action item with the given description exists

### `getLocalActionItem(byBackendId backendId: String)`

Get a single action item by its surfaced id (backend id or "local_<rowid>")

### `getFilterCounts()`

Get count of action items by filter criteria (for filter tag counts)

### `getActionItem(id: Int64)`

Get an action item by local ID

### `getActionItemByBackendId(_ backendId: String)`

Get an action item by backend ID

### `getAllScoredTasks()`

Returns all active scored tasks for batch-syncing scores to backend

### `getUnsyncedActionItems(includeRecent: Bool = false)`

Get action items that haven't been synced to backend yet
- Parameter includeRecent: When true, skips the 30-second age filter (used when syncing
items created via raw SQL where no API call is in-flight).

### `getPendingBackendDeletionIds()`

Backend IDs whose deletion the server has not yet acknowledged.

### `getTopRelevanceTasks(limit: Int = 30)`

Get active tasks with the highest relevance (lowest score = most important)

### `getRecentActiveTasks(limit: Int = 30)`

Get most recently created active tasks

### `getRelevanceScoreRange() async throws -> (min: Int, max: Int)`

Get the current relevance score range (min and max) for active tasks

### `getRecentCompletedTasks(limit: Int = 10) async throws -> [(id: Int64, description: String)`

Get recent completed tasks

### `getRecentDeletedTasks(limit: Int = 10, deletedBy: String? = "user")`

Get recent user-deleted tasks (deletedBy = "user")

### `getAllEmbeddings() async throws -> [(id: Int64, embedding: Data)`

Get all embeddings for loading into memory index

### `getItemsMissingEmbeddings(limit: Int = 100) async throws -> [(id: Int64, description: String)`

Get action items missing embeddings (for backfill)

### `getAllAITasks(limit: Int = 10000)`

Get ALL incomplete AI tasks regardless of score status (for full rescore)

### `getScoredAITasks(limit: Int = 10000, minDate: Date? = nil)`

Get AI tasks that have been scored, ordered by score ascending (1 = most important)
- Parameter minDate: If set, only return tasks created or due after this date

### `getTopScoredNoDeadlineTask()`

Get the top scored AI task with no due date (score 1 = most important)

### `getStats() async throws -> (total: Int, completed: Int, pending: Int, unsynced: Int)`

Get action item storage statistics
