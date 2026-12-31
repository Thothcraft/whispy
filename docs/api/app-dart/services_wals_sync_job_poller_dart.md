# `sync_job_poller.dart`

<small>`services/wals/sync_job_poller.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/sync_job_poller.dart)</small>

## class `SyncJobMissingStore`

Account-wide request admission shared by WAL and Transcribe Later polling.
Wake coalescing bounds concurrency, but cannot bound requests over time.
Durable first-404 observations, so missing-job confirmation survives app
restarts. Without it a large dead backlog is re-polled from scratch in every
process and never confirmed (2026-10 expiry-retired handles).

## class `PreferencesSyncJobMissingStore implements SyncJobMissingStore`

### `load()`

### `save(Map<String, int> firstMissingEpochMs)`

## class `SyncJobPoller`

### `persistMissingWith(SyncJobMissingStore store)`

Enables durable missing-job confirmation; the app singleton opts in at
startup so isolated pollers in tests stay hermetic.

### `_loadMissing()`

### `_saveMissing()`

### `validateOwner(UploadFilesResult result)`

Job ids are immutable. Never adopt an owner already proven expired in this
session, even when an older server returns it again with a 409.

### `beginPass()`

### `confirmable(String id)`

### `compare(String a, String b)`

### `defer(String jobId, int milliseconds)`

### `fetch(String jobId, Future<SyncJobFetch> Function(String) fetcher)`

## extension `SyncRateLimitCooldown on SyncRateLimitKind`
