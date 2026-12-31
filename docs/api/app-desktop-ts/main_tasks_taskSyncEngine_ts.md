# `taskSyncEngine.ts`

<small>`main/tasks/taskSyncEngine.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/tasks/taskSyncEngine.ts)</small>

## type `TaskDeletion =`

## type `BackendActionItem =`

## class `HttpError extends Error`

### `constructor(readonly status: number)`

## Functions

### `emitDeletions(ids: number[])`

### `tombstoneDelete(backendId: string)`

### `clearTombstone(backendId: string)`

### `isTombstoned(backendId: string)`

True while a delete for this backend_id is unresolved. Lazily evicts on expiry.

### `toEpochMs(iso: string | null | undefined)`

### `errName(e: unknown)`

### `rateLimitKey(method: string, path: string)`

### `fetchIdCensus(completed: boolean, external?: AbortSignal)`

### `broadcastTasksChanged()`

### `emitTaskOpFailed(failure: TaskOpFailure)`

### `updateBody(fields: TaskUpdateFields)`

### `maybeReconcile(apiIds: string[], now: number, force = false)`

### `maybeReconcileCompleted(apiIds: string[], now: number, force = false)`

### `uidFromToken(token: string)`

### `runFullSync(epoch: number, external?: AbortSignal)`

### `fetchCensusKeep(external?: AbortSignal)`

Both census buckets, deduped — the authoritative "live remotely" keep-set.

### `doBackgroundSync()`

### `pushCreate(localId: number, fields: TaskCreateFields, epoch: number)`

### `pushToggle(backendId: string, completed: boolean, epoch: number)`

### `pushDelete(backendId: string, epoch: number)`

### `restoreDeletedRow(backendId: string, item: BackendActionItem)`

### `doReconcile()`
