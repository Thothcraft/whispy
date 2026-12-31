# `LocalProjectionStore.swift`

<small>`LocalInference/LocalProjectionStore.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/LocalInference/LocalProjectionStore.swift)</small>

## struct `StoredClientProjection : Sendable, Equatable`

Exact stored `client_processing` bytes. A retry must send `json` unchanged.

## protocol `LocalProjectionStoring : Sendable`

### `load(sessionId: Int64)`

### `save(sessionId: Int64, projection: StoredClientProjection)`

## actor `MemoryLocalProjectionStore : LocalProjectionStoring`

In-process store for hermetic summarizer tests. Not the production path.

### `load(sessionId: Int64)`

### `save(sessionId: Int64, projection: StoredClientProjection)`

## actor `GRDBLocalProjectionStore : LocalProjectionStoring`

GRDB-backed store against `transcription_sessions.clientProcessingJson`.

The queue is injected so tests can use an in-memory database that has run
only `addClientProcessingProjection`. Production passes the Rewind pool.

### `load(sessionId: Int64)`

### `save(sessionId: Int64, projection: StoredClientProjection)`
