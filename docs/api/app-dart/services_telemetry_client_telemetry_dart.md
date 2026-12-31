# `client_telemetry.dart`

<small>`services/telemetry/client_telemetry.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/telemetry/client_telemetry.dart)</small>

## class `UploadMirror`

One admitted upload attempt, mirrored into the frozen upload family.

## class `_UploadAttempt`

## class `_ProcessingAnchor`

## class `ClientTelemetry`

Flutter client telemetry. Migration and PostHog retirement stay off until
the parent enables them. Callers must not await this type on capture paths.

### `onBackground()`

### `observeUpload(UploadMirror mirror)`

### `_drop(String ownerId, String reason)`

### `_armTimer()`
