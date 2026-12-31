# `client_telemetry_outbox.dart`

<small>`services/telemetry/client_telemetry_outbox.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/telemetry/client_telemetry_outbox.dart)</small>

## class `TelemetryHttpResult`

## enum `TelemetryHttpKind`

## class `AcceptedUploadJob`

### `fromJson(Map<String, Object?> json)`

## class `ClientTelemetryStore`

## class `MemoryTelemetryStore implements ClientTelemetryStore`

### `read()`

### `write(Map<String, dynamic> document)`

## class `FileTelemetryStore implements ClientTelemetryStore`

JSON document on local disk. A failed read starts empty; a failed write
leaves the in-memory outbox intact for the next persist.

### `_file()`

### `read()`

### `write(Map<String, dynamic> document)`

## class `ClientTelemetryOutbox`

Per-owner durable outbox. Transport failures stay inside this type.

### `attachStore(ClientTelemetryStore next)`

Swaps persistence before the first load. A loaded outbox keeps its store
so an in-flight owner is not silently rebound.

### `schedule(Future<void> Function() operation)`

### `acceptedJob(String jobId)`

### `rememberAcceptedJob(String jobId, AcceptedUploadJob job)`

### `saveAcceptedJob(String jobId, AcceptedUploadJob job)`

### `add(ClientTelemetryObservation observation)`

### `recordDrop(String ownerId, String reason)`

### `takeAcceptedJob(String jobId)`

### `enqueue(ClientTelemetryObservation observation)`

### `_ensureLoaded()`

### `_enqueueNow(ClientTelemetryObservation observation)`

### `_contextValid(ClientTelemetryObservation observation)`

### `_trim(String ownerId, DateTime now)`

### `_trimAcceptedJobs(String ownerId)`

### `_ownerBytes(String ownerId)`

### `_maybeFlushFull(String ownerId)`

### `_addDrop(String ownerId, String reason, int count)`

### `_persist()`

### `_flushOwner(String ownerId)`
