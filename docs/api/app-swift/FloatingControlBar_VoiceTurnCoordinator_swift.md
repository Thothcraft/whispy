# `VoiceTurnCoordinator.swift`

<small>`FloatingControlBar/VoiceTurnCoordinator.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/VoiceTurnCoordinator.swift)</small>

## class `VoiceTurnSnapshotObservation`

### `cancel()`

## protocol `VoiceTurnDeadlineScheduling`

## class `TaskVoiceTurnDeadlineScheduler : VoiceTurnDeadlineScheduling`

## struct `VoiceTurnTimelineEntry : Equatable, Sendable`

## struct `VoiceNonHubCompletionToken : Equatable, Sendable`

## enum `VoiceNonHubCompletionOutcome : Equatable, Sendable`

## class `VoiceTurnCoordinator`

### `reserveEffectIdentity()`

Reserves an identity from the authoritative turn generation for an async
physical-driver operation. A callback must return this exact identity.

Effects are deliberately drained FIFO. An effect handler can therefore
reserve an identity while the coordinator is still draining the effect
that invoked it (for example, `prepareHubInput` after `hubReady`). In
that case the reservation is already queued ahead of every subsequent
scoped event from that handler; it is safe to return the identity without
waiting for the reducer to apply it synchronously.

### `nonHubCompletionToken(for turnID: VoiceTurnID? = nil)`

Captures the exact non-hub provider generation before an asynchronous chat
request starts. Completion must return this token; reading the current turn
only when a callback arrives can otherwise attribute A's callback to B.

### `canCommitHubTurn(_ turnID: VoiceTurnID)`

### `releaseOutput(_ lease: VoiceOutputLease)`

### `noteOutputProgress(_ lease: VoiceOutputLease)`

### `fullAnswerDrained(turnID: VoiceTurnID)`

True when the turn's full-answer playback has drained. Captured before a
barge-in terminalizes the turn, because terminal processing consumes the
per-turn duration this is derived from.

### `providerResponseFinished(turnID: VoiceTurnID)`

True when the given (still-active) turn's provider response has finished,
meaning its accumulated answer text is complete rather than a fragment.

### `setEffectHandler(_ handler: EffectHandler?)`

### `setSnapshotHandler(_ handler: SnapshotHandler?)`

### `observeSnapshots(_ handler: @escaping SnapshotHandler)`

### `requireCurrentOwner(for turnID: VoiceTurnID)`

### `terminateForEffectiveOwnerTransition(previousOwnerID: String?)`

### `publish(_ fact: VoiceTurnFact)`

Publishes a physical-driver fact. Lifecycle events are intentionally not
visible from this app target; only `VoiceTurnDomain` can construct them.

### `timelineSnapshot()`

### `refreshPresentation()`

### `applyDebugPresentationState(_ state: VoiceTurnDebugPresentationState)`

### `setUnscopedResponseActive(_ active: Bool)`

Non-PTT chat playback shares the floating pill, but it must not bypass the
presentation owner. Active PTT turns always use turn-scoped projection
events instead, so a late chat callback cannot clear their glow.

### `reset()`
