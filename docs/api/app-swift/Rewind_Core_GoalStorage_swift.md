# `GoalStorage.swift`

<small>`Rewind/Core/GoalStorage.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/GoalStorage.swift)</small>

## enum `GoalStorageError : LocalizedError`

## actor `GoalStorage`

### `invalidateCache()`

Invalidate cached DB queue (called on user switch/sign-out)

### `getLocalGoals(activeOnly: Bool = true)`

Get local goals, optionally filtered to active-only

### `syncServerGoals(_ goals: [Goal])`

Batch upsert from API response and reconcile.
The API only returns active goals, so any local synced goal NOT in the
response has been deleted/completed on the server — mark it inactive.

### `syncServerGoal(_ goal: Goal)`

### `insertLocalGoal(_ record: GoalRecord)`

### `markSynced(id: Int64, backendId: String)`

Mark a local goal as synced with backend ID

### `getUnsyncedGoals()`

Get unsynced goals for background sync

### `updateProgress(backendId: String, currentValue: Double)`

Update progress for a goal by backendId

### `softDelete(backendId: String)`

Soft-delete a goal by backendId

### `markCompleted(backendId: String)`

Mark a goal as completed by backendId
