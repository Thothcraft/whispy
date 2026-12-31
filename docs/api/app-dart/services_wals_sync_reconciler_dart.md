# `sync_reconciler.dart`

<small>`services/wals/sync_reconciler.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/sync_reconciler.dart)</small>

## class `SyncReconciler`

Drives [LocalWalSyncImpl.reconcileUploadedWals] off the upload critical
path. [RecordingTransferCoordinator] owns when a pass runs; this service
remains the callee that resolves already-uploaded server jobs.

All state lives in the persisted WAL list, so this survives navigation and
app-kill — a fresh process just `poke`s on startup and resumes. Scheduling
only; the WAL state transitions + persistence live in [LocalWalSyncImpl].

### `attach(LocalWalSyncImpl phone, ConversationSurfaceCallback onConversations)`

### `poke()`

Run one reconcile pass now. Wake coalescing belongs to
[RecordingTransferCoordinator], so a caller never loses a recovery event
because a previous pass is in flight.

### `_reschedule()`

### `onForeground()`

App came to the foreground — resume fast cadence and check immediately.

### `onBackground()`

App backgrounded — stop the reconcile timer. An in-flight Android
transfer keeps its own FGS/wake lock until that pass completes or cancels
(#5221); this timer must not start a new drain from screen-off.

### `dispose()`
