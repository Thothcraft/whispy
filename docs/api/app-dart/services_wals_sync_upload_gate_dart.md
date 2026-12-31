# `sync_upload_gate.dart`

<small>`services/wals/sync_upload_gate.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/sync_upload_gate.dart)</small>

## class `SyncRecordingWaitException extends SyncUploadHttpException`

Raised before dispatch when this recording has an active custody wait.

## class `SyncUploadGate`

Account-global admission gate for every `custody upload` upload.

Uploads are serialized so independent WAL, live-capture, and Transcribe
Later loops cannot race past a newly established cooldown. Persisted fair-
use state is reconciled through a single in-flight status request before an
upload is admitted.

### `_emitProductionTelemetry(String eventName, Map<String, dynamic> properties)`

### `prepareToUpload()`

Reconciles a previously confirmed fair-use restriction with the server.
Returns whether uploads are currently allowed after all cooldowns.

### `reconcileFairUseStatus()`

Single-flight authoritative fair-use reconciliation.

### `_reconcileFairUseStatus()`

### `_durationSeconds(DateTime startedAt)`

### `_latencyMs(DateTime startedAt)`

### `_emitTelemetry(String eventName, Map<String, dynamic> properties)`

## class `RecordingUploadTelemetry`

### `totalBytes(List<File> files)`

### `failureClass(Object error)`

## class `SyncOfflineQueueQuarantinedException implements Exception`

Raised when the server cutover control quarantines legacy offline uploads.
