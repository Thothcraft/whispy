# `client_telemetry_schema.dart`

<small>`services/telemetry/client_telemetry_schema.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/telemetry/client_telemetry_schema.dart)</small>

## class `ClientTelemetrySchema`

Frozen client-telemetry schema helpers (transport contract v1).

Attributes are exhaustive per family. Unknown keys are never added.

### `utcIso(DateTime time)`

### `canonicalJson(Object? value)`

### `mapIngressPhase(String phase) => switch (phase)`

### `mapWedgeTrigger(String trigger) => switch (trigger)`

### `mapVendor(String analyticsVendor) => switch (analyticsVendor)`

## class `ClientTelemetryObservation`

### `fromJson(Map<String, Object?> json)`
