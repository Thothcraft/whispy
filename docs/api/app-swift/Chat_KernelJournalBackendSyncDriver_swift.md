# `KernelJournalBackendSyncDriver.swift`

<small>`Chat/KernelJournalBackendSyncDriver.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/KernelJournalBackendSyncDriver.swift)</small>

## actor `KernelJournalConversationBarrier`

Per-conversation reader/writer barrier for physical backend transport.

Sync POSTs may overlap each other, but DELETE is exclusive and has priority
once requested. Keeping this below the durable kernel outbox closes the
final URLSession race: an old-generation POST cannot land after DELETE, and
a new-generation POST cannot start until every queued DELETE has settled.

### `beginSync(conversationId: String)`

### `endSync(conversationId: String)`

### `beginDelete(conversationId: String)`

### `endDelete(conversationId: String)`

### `snapshot(conversationId: String)`

## struct `Snapshot : Equatable, Sendable`

## actor `KernelJournalBackendSyncDriver`

Physical backend transport for the kernel-owned outbox. This is the only
Swift caller allowed to POST durable chat turns; retry, ordering, and
acknowledgement state remain in omi-agentd.

### `sync(_ request: Request)`

### `reconcile(_ request: ReconcileRequest)`

## struct `Request : Sendable, Equatable`

## struct `Receipt : Sendable, Equatable`

## enum `DeleteTargetKind : String, Sendable`

## struct `DeleteRequest : Sendable, Equatable`

## struct `ReconcileRequest : Sendable, Equatable`

## struct `ReconcilePage : Sendable`

## struct `ReconcileTurn : Sendable, Equatable`
