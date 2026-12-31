# `wal_backlog_telemetry.dart`

<small>`services/wals/wal_backlog_telemetry.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/wal_backlog_telemetry.dart)</small>

## class `WalBacklogTelemetry`

Count-only observations. No identifiers, paths, content, or client sampling.
The PostHog ingestion keep-list is a separate operator-owned requirement.

### `flushPendantDrops()`

Called synchronously at the start of a flush: arrivals during its I/O
belong to the next window. Empty windows emit nothing.

### `clearUserData()`

### `_safeEmit(RegisteredEvent event)`
