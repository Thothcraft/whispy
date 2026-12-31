# `StagedTaskStorage.swift`

<small>`Rewind/Core/StagedTaskStorage.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/StagedTaskStorage.swift)</small>

## struct `CanonicalCaptureReceipt : Equatable, Sendable`

## enum `CanonicalCaptureDeliveryDecision : Equatable, Sendable`

Single atomic decision for whether a local outbox row may call backend create.
Closes the first-writer dual-create window and the dismiss-vs-reuse race in one
DB transaction immediately before delivery.

## enum `CanonicalReceiptInvalidationError : Error, Equatable, LocalizedError`

## actor `StagedTaskStorage`

Actor-based storage manager for staged tasks awaiting promotion to action_items.
Mirrors a subset of ActionItemStorage methods but operates on the staged_tasks table.

### `invalidateCache()`

### `insertLocalStagedTask(_ record: StagedTaskRecord, authorization: LocalMutationAuthorization = .unrestricted)`

### `insertWithScoreShift(_ record: StagedTaskRecord)`

Insert with score shift — pushes existing tasks with same or lower score down by 1

### `markSynced(id: Int64, backendId: String, source: String? = nil)`

### `getUnsyncedStagedTasks(limit: Int = 50)`

Get unsynced staged tasks for retry

### `discardCanonicalOutbox(id: Int64, authorization: LocalMutationAuthorization)`

### `getUnsyncedCanonicalOutbox(limit: Int? = nil)`

### `getCanonicalCaptureReceipt(id: Int64)`

### `getRecentCanonicalCandidateDescriptions(limit: Int = 30)`

Pending canonical Candidates are represented locally by completed outbox
rows: `completed` means delivery processing finished, not that the user's
task is complete. Surface their descriptions as already-captured evidence
so extraction does not mistake them for finished work or omit them.

### `getAllStagedTasks(limit: Int = 10000)`

Get all active (non-completed, non-deleted) staged tasks

### `getScoredStagedTasks(limit: Int = 100)`

Get staged tasks ordered by relevance score (best first)

### `getAllScoredTasks() async throws -> [(id: String, score: Int)`

Get all scored tasks with backend IDs for syncing scores to backend

### `deleteByBackendId(_ backendId: String)`

Hard-delete a staged task by backend ID (after promotion)

### `deleteById(_ id: Int64)`

Hard-delete a staged task by local ID

### `applySelectiveReranking(_ reranks: [(backendId: String, newPosition: Int)])`

Apply selective re-ranking from Gemini response

### `updateEmbedding(id: Int64, embedding: Data, authorization: LocalMutationAuthorization)`

### `getAllEmbeddings() async throws -> [(id: Int64, embedding: Data)`

### `getStagedTask(id: Int64)`

Get a single staged task by local ID (for vector search fallback)

### `getItemsMissingEmbeddings(limit: Int = 100) async throws -> [(id: Int64, description: String)`

Get staged tasks missing embeddings (for backfill)

### `countActiveStagedTasks()`

## enum `MarkSyncedResult`

## enum `MarkReceiptResult : Sendable`

## enum `CanonicalOutboxRejectionOutcome : Equatable`
