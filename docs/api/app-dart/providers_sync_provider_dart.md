# `sync_provider.dart`

<small>`providers/sync_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/sync_provider.dart)</small>

## enum `WalStatusFilter`

## enum `WalDisplayFilter`

## class `SyncProvider extends ChangeNotifier implements IWalServiceListener, IWalSyncProgressListener`

### `_endPhaseWork()`

### `notifyListeners()`

### `setStatusFilter(WalStatusFilter filter)`

### `retryNeedsAttentionWals()`

Retry every recording in [retryableAttentionWals]. The automatic drain
skips a recording once its budget is spent, so a plain [syncWals] from
the Needs Attention card left every one of them where it was; grant the
fresh budget a per-recording Retry gives ([syncWal]) before draining.

### `walsForDisplayFilter(WalDisplayFilter filter)`

Filtered + sorted list for the redesigned page's segmented filter.

### `keep(Wal w)`

### `applySyncedCopyRetention()`

Applies the auto-remove synced-copies retention preference immediately
(called when the user enables the toggle). Best-effort; failures are
swallowed — the sweep re-runs on the next sync pass regardless.

### `getWalById(String walId)`

Get a WAL by ID from the current list

### `clearUserData()`

Wipes published sync state and invalidates in-flight work. Durable WAL
writes already issued stay bound to the account that admitted them; their
completion must not publish into the next session.

### `_initializeProvider()`

### `_onRateLimiterChanged()`

### `_attachTransferCoordinator(int generation)`

Wait for persisted WALs before attaching the single recovery owner, so
its sole startup wake cannot race an empty in-memory inventory.

### `_onTransferPassTimedOut(WakeTrigger trigger, Duration limit)`

The abandoned pass may still hold a BLE storage read or an upload; cancel
it so the next pass does not contend with it.

### `_reconcileAdmittedWals()`

### `_onReconciledConversations(SyncLocalFilesResponse result, int generation)`

Called by the reconciler when a background job finished and produced
conversations. Surfaces them without disturbing an active sync.

### `_discoverPendingWals()`

### `_drainEligibleWals()`

### `drainForTesting()`

### `_drainLiveCaptureWals()`

### `_onAudioPlayerStateChanged()`

### `_updateSyncState(SyncState newState, [int? generation])`

### `_refreshWals(int generation)`

### `_publishSyncedCompletions(int generation)`

Post-refresh publication for sync completions, once per coalesced refresh
instead of once per finished WAL. Every producer of [onWalSynced] follows
it with [onWalUpdated] in the same operation, so the trailing refresh
always sees the burst's final state.

### `getWalStats()`

### `deleteWal(Wal wal)`

### `deleteAllSyncedWals()`

### `deleteAllPendingWals()`

### `deleteAllClearableWals()`

Clears every local recording category. Unlike the retryable Pending
action, this deliberately includes terminally corrupted phone WALs.

### `_syncWalsDirect(int generation)`

### `syncWal(Wal wal)`

### `_isTransferSeamBusy()`

### `_recordNewlyAcceptedUploads()`

### `_hasConversationResults(SyncLocalFilesResponse result)`

### `_pendantRecordingMessage()`

### `_pendantFullMessage()`

### `_formatSyncError(dynamic error, Wal? wal)`

### `retrySync()`

### `clearSyncResult()`

### `setStorageFilter(WalStorage? filter)`

### `clearStorageFilter()`

### `_processConversationResults(SyncLocalFilesResponse result, int generation)`

### `isFullySynced(SyncedConversationPointer pointer)`

### `toggleWalPlayback(Wal wal)`

### `shareWalAsWav(Wal wal)`

### `seekToPosition(Duration position)`

### `getWaveformForWal(String walId)`

### `_generateWaveformInBackground(Map<String, dynamic> params)`

### `onWalUpdated()`

### `_cancelQueuedWalUpdates()`

### `_scheduleWalUpdate()`

### `unawaited(refresh.whenComplete(()`

### `onStatusChanged(WalServiceStatus status)`

### `cancelSync()`

Cancel ongoing sync operation.
If batches already completed, immediately shows their conversation results.

### `transferWalToPhone(Wal wal)`

Transfer a single WAL from device storage (SD card or flash page) to phone storage

### `dispose()`

## Functions

### `sortSyncedConversationPointers(Iterable<SyncedConversationPointer> pointers)`
