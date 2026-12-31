# `device_health_telemetry.dart`

<small>`utils/analytics/device_health_telemetry.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/analytics/device_health_telemetry.dart)</small>

## class `DeviceHealthTelemetry`

Aggregates only. The local device id is used for deduplication and never emitted.

### `_availablePreferences()`

### `_writeOutage(id, (record, now)`

### `hasObservation(Map<String, dynamic> diagnostics, DateTime day)`

### `bucket(num value, List<int> limits)`

### `rollup(Map<String, dynamic> diagnostics, DateTime day)`

### `_audioEvidenceAt(Map<String, dynamic> diagnostics, int connectedAt)`

Latest packet time that proves audio on the link that began at [connectedAt].
Day buckets are midnight, so a same-day count is proof only with `last_at`
(or a bucket that itself starts at or after the link).

### `add(Object? start, Object? at)`

## class `_PendingOutageWrite`
