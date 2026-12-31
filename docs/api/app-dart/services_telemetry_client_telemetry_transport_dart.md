# `client_telemetry_transport.dart`

<small>`services/telemetry/client_telemetry_transport.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/telemetry/client_telemetry_transport.dart)</small>

## Functions

### `installClientTelemetryTransport()`

Wires the process-wide client telemetry transport. Safe to call when the
migration flag is off; sending still no-ops until observations are enqueued.
