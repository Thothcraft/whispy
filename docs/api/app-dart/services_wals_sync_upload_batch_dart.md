# `sync_upload_batch.dart`

<small>`services/wals/sync_upload_batch.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/sync_upload_batch.dart)</small>

## Functions

### `_takeWithinBudget(Iterable<Wal> wals)`

### `_captureEvidenceClaim(Wal wal, String name)`

### `_syncWalAudioStart(Wal wal)`

### `_encodeCaptureEvidenceClaims(List<Map<String, dynamic>> claims)`

### `captureEvidenceUploadHeader(List<Wal> wals, List<File> files)`

Optional S1 file-position claim. The upload remains valid when a legacy or
mixed batch cannot make a single bounded claim; the server then records
unknown coverage instead of inventing positions from timestamps.

### `_walLocationBatchKey(Wal wal)`

### `recordingGroupKeys(List<Wal> wals)`

Per-WAL share-cap group keys for [wals]: WALs carrying a conversation or
recording-session identity keep [recordingGroupKey]. Id-less WALs — device
imports (StorageSync → persistDeviceChunk, and the legacy SD card path)
carry neither id, so their tuple key is the same null|null|false| for every
recording on every device — instead key by contiguous audio run on one
device, which is the recording boundary the cap means to count (#14688).

Pass the full WAL list, not the drain's candidates: uploaded members stay
listed, so a run's key (anchored at its first chunk) stays stable while the
run uploads, defers and re-enters later passes. A batch may still span a
run boundary — [nextSyncUploadBatch] merges id-less WALs up to its audio
budget — but it counts toward its first member's run, and a deferred run
never rides along while it waits: the drain drops deferred groups from the
candidate list until nothing else is pending, at which point they resume.

### `nextSyncUploadBatch(List<Wal> pending, int nowSeconds)`

Upload priority for a pending set: live capture first (newest first), then
the historical backlog oldest first, then unknown/future clocks. Untrusted
clocks remain eligible for recovery, without spending valid audio's turn or
contaminating its request with an invalid-date refusal.

Live capture keeps newest-first because only it can still claim a capture
manifest and reach its still-running conversation. Everything older is
racing a hard server deadline — `SYNC_BACKFILL_MAX_AGE_SECONDS` (60 days in
prod, 30 on dev; mirrored as `serverSyncLookbackSeconds`), after which the upload is refused with `backfill_lookback_exceeded` and the
recording can never sync. A drain that is interrupted (rate-limit break,
cancelled run, app backgrounding) truncates from the tail, so ordering
history newest-first starved exactly the recordings with the least recovery
time left; oldest-first makes every interruption cost the newest audio,
which has the most slack, instead.
