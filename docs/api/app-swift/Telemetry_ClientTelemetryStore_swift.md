# `ClientTelemetryStore.swift`

<small>`Telemetry/ClientTelemetryStore.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Telemetry/ClientTelemetryStore.swift)</small>

## class `ClientTelemetryStore : @unchecked Sendable`

Per-owner outbox. Owner ids stay in this local file and never enter the request body.
The transport actor is the only caller; the class is not independently synchronized.

### `observations(ownerID: String)`

### `knownOwnerIDs()`

### `enqueue(_ observation: ClientTelemetryObservation, now: Date)`

### `expire(ownerID: String, now: Date)`

### `incrementAttempts(ownerID: String, eventIDs: Set<UUID>)`

### `setNotBefore(ownerID: String, until: Date)`

sol blocker: durable parking window (429 Retry-After over the honored
cap). Persisted inside the owner record so a restart respects it.

### `notBefore(ownerID: String)`

### `remove(ownerID: String, eventIDs: Set<UUID>)`

### `purgeOwner(_ ownerID: String)`

### `purgeOwners(except ownerID: String?)`

### `note(_ reason: ClientTelemetryDropReason, bytes: Int = 0)`

### `integer(_ key: String)`
