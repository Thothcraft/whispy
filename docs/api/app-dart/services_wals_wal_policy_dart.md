# `wal_policy.dart`

<small>`services/wals/wal_policy.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/wal_policy.dart)</small>

## extension `CaptureEndAcceptance on LocalWalSyncImpl`

## extension `_PendantBufferPolicy on LocalWalSyncImpl`

### `_countPendantBuffered()`

## class `WalRetentionRisk`

## extension `InvalidCaptureTimeRepair on LocalWalSyncImpl`

Capture-time refusals keep their original bytes and clocks for a later
server correction. Recovery needs no install migration or receipt.

### `reserveClockRecoveryBudget(List<Wal> batch, int generation, int nowSeconds)`

### `completeClockRecoveryTurn(int generation)`

### `reserveRefusalRetries(List<Wal> wals, int generation, int nowSeconds)`

### `applyUploadRefusals(List<Wal> wals, int generation, SyncUploadHttpException error)`

## extension `NativeCustodyInventory on LocalWalSyncImpl`

Lookup/proof helpers shared by native custody producers.

### `nativeWalForFileName(String name)`

## extension `_WalConversationCompletion on LocalWalSyncImpl`

Only acknowledged jobs publish Home updates, after the ledger save succeeds.

### `_publishConversationCompletions(List<SyncLocalFilesResponse> completed, int generation)`

## extension `WatchCustodyJournal on LocalWalSyncImpl`

### `refreshWatchCoverage(WatchLiveCoverage coverage)`

### `_observeNativeUpload(Iterable<Wal> wals)`

## Functions

### `walCoveredByTranscript(Wal wal, List<(int, int)> transcriptSpans, int conversationStartSeconds)`

### `transcriptStartOnDevice(Iterable<(String, double)> segmentEnds, Map<String, int> lastArrivals)`

Where a saved transcript starts on the phone's clock, from when its live segments last arrived:
each arrives a moment after the segment's end, so arrival minus end is that start plus the
transcription delay. The median ignores stray matches; non-finite ends and non-positive arrivals
are skipped, and null means no usable live arrival.

### `syncServerUnavailablePauseSeconds(int streak)`

### `_currentWalOwnerUid()`

The owner stamp for records created in this session: the signed-in uid,
or a fixed marker when there is none (anonymous/pre-auth capture).
