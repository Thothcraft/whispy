# `ClientTelemetryTransport.swift`

<small>`Telemetry/ClientTelemetryTransport.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Telemetry/ClientTelemetryTransport.swift)</small>

## actor `ClientTelemetryTransport`

Owner-scoped outbox for `POST /v1/telemetry/client/batches`.

One batch is in flight. Event ids are frozen at creation and reused across
retries. Logout and account swap purge the previous owner's pending rows
instead of sending them with the new token. Transport failure never throws
to capture, recording, or delivery callers.

### `enqueue(_ observation: ClientTelemetryObservation)`

### `recordDrop(_ reason: ClientTelemetryDropReason)`

### `purgeOwner(_ ownerID: String)`

### `purgeOwnersExceptCurrent()`

### `dropCounts()`

### `pending(ownerID: String)`

### `flush()`
