# `ChatTurnLifecycle.swift`

<small>`Chat/ChatTurnLifecycle.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ChatTurnLifecycle.swift)</small>

## enum `ChatTurnRevocationReason : Equatable, Sendable`

## class `ChatTurnLifecycle`

### `revoke(_ reason: ChatTurnRevocationReason)`

### `complete()`

## enum `State : Equatable, Sendable`

## struct `ChatQueryResultAuthority`

## struct `ChatSendLockOwnership : Equatable, Sendable`

Generation ownership for ChatProvider's single-send bridge lock.

A stopped turn can finish unwinding after the stop grace period has already
released the bridge and a newer turn has acquired it. Cleanup from the old
task may release only the generation it originally acquired.

## struct `ChatTerminalTargetRegistry <T>`

Generation-keyed ownership for terminal side effects that can race a late
adapter result (journal status/callback today). Claim removes the target
atomically, so only one path can finalize it and an older path cannot consume
a newer generation's work.

## class `ChatJournalWriteCoordinator`

### `beginTerminalization(messageID: String)`

### `retryTerminalization(_ operation: @MainActor () async -> Bool)`

Retry one idempotent terminal journal operation after transient local
projection failure. The caller must first claim terminalization ownership;
this helper never reopens that ownership or permits a streaming update.

### `cancelAll()`

## class `ChatTurnCallbackQueue : @unchecked Sendable`

Collects bridge callbacks that were emitted before `query()` returned so
ChatProvider can apply them before it finalizes the visible response.

Agent adapters invoke callbacks synchronously but those callbacks hop to the
main actor. Without an explicit drain, the query continuation can win that
hop and persist a response before its last delta or tool event is applied.

### `submit(_ operation: @escaping @MainActor @Sendable () async -> Void)`

Every adapter callback crosses this one admission gate. Keeping the
generation and lifecycle checks here prevents a newly added callback from
accidentally bypassing stop/supersession authority.

### `drain()`
