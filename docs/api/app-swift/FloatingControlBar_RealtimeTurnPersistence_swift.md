# `RealtimeTurnPersistence.swift`

<small>`FloatingControlBar/RealtimeTurnPersistence.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/RealtimeTurnPersistence.swift)</small>

## enum `RealtimeHubContinuityRestore`

Rebuilds hub decisions from kernel-owned continuity facts after relaunch.
Hub maps die with the process; stable turn IDs already in the kernel journal
(or its typed voice-context snapshot) are the durable ownership signal.

## enum `RealtimeTurnJournalAuthority`

## struct `RealtimeTurnPersistenceReceipt : Equatable`

A single kernel write is an obligation of one stable continuity key.  The
controller may have several turns in flight while a barge-in replaces a
physical session, so completion of B must never supersede A's receipt.

## struct `RealtimeStreamingJournalProjection : Equatable`

The two stable journal IDs for an in-flight realtime turn. This is deliberately
only an in-memory write coordinator: the kernel journal remains the transcript
authority, including after process restart.

### `userMessage(text: String)`

### `assistantMessage(text: String, isStreaming: Bool)`

## class `RealtimeStreamingJournalWriteLedger`

### `contains(continuityKey: String)`

### `projection(for continuityKey: String)`

### `awaitPendingWrites()`

### `cancelAll()`

### `cancel(continuityKey: String)`

Cancels a single continuity key's projection so a later canonical receipt
(e.g. an accepted spawn_agent) can take over without competing writes.

## enum `FinalizationResult : Equatable`

## class `RealtimeTurnPersistenceLedger`

### `consumeReceipt(for continuityKey: String)`

Awaits the exact obligation for this logical turn and consumes only its
receipt.  A concurrent B write cannot alter A's outcome.

### `receipt(for continuityKey: String)`

### `recordAcceptedReceipt(for continuityKey: String)`

Use only for a kernel mutation that was atomically accepted by a different
authority (currently `spawn_agent`).  It gives that exact continuity key a
finalization receipt without inventing a second provider-exchange write.
Idempotent: recording the same key's acceptance twice (e.g. a duplicate
external acceptance callback) writes the same `accepted: true` payload
both times, so it is safe to call more than once without an assertion.

### `awaitPendingObligations()`

Repeatedly observes pending obligations because a new turn may enqueue a
write while an earlier write is suspended.  It never serializes unrelated
continuity keys.

### `cancelAll()`

Owner replacement revokes every local waiter.  An ignored cancellation can
still complete its kernel RPC, but its old obligation is forbidden from
removing or writing over any newer key's state.

## struct `InterruptedTurnPayload : Equatable`

## struct `SealedCompletedVoiceJournalRow`

The assistant row a voice turn's funnel sealed `.completed` at
provider-response-finish, before the reducer's playback fence resolved.
Consumed by the reducer's terminal: when the answer never reached the user,
the sealed row is revised through the payload-free terminal-revision update
(`VoiceJournalSealedRowRevisionPolicy`) — its content and canonical
metadata stay exactly as sealed. Journal-write bookkeeping only — the
reducer remains the lifecycle owner (INV-VOICE-1), and the kernel journal
stays the one transcript authority (INV-CHAT-1).

## enum `RealtimeProviderFailureContinuity`

Resolves and records the visible portion of a provider-failed turn before
terminal cleanup clears its transcript. The provider callback invokes this
policy before sending the terminal reducer event, which makes the ordering
deterministic and directly testable without a live socket.

## struct `RealtimeHubTranscriptResolution : Equatable`

## enum `RealtimeHubTranscriptPolicy`
