# `RealtimeHubController.swift`

<small>`FloatingControlBar/RealtimeHubController.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/RealtimeHubController.swift)</small>

## class `RealtimeExternalRunAnswerAccumulator`

### `append(_ delta: String)`

### `replace(with finalText: String)`

## class `RealtimeHubController : NSObject, RealtimeHubSessionDelegate`

### `isOwnerScopeCurrent(_ scope: RealtimeHubOwnerScope)`

### `isAuthorizedLocalProfileTransport(_ source: RealtimeHubSession? = nil)`

### `discardSessionAfterOwnerChange()`

Account replacement is a hard physical boundary: detach the old socket,
cancel any reducer turn still owned by it, and discard its rendered context
before the replacement account can warm a session.

### `installOwnerBoundaryFixture(ownerID: String)`

Installs a detached, never-started physical session so owner-boundary
tests exercise the production controller without network or wall clocks.

### `settleOwnerBoundaryExternalRunTerminalizations()`

Deterministically awaits and reconciles every tracked terminalization so
tests inspect the same pruning policy as the production completion task.

### `discardMismatchedSessionIfNeeded()`

### `beginMint(ownerScope: RealtimeHubOwnerScope)`

### `releaseMint(generation: UInt64, ownerScope: RealtimeHubOwnerScope)`

### `failoverToAlternateProvider(reason: String = "other", mintAttemptId: String? = nil)`

### `failoverReason(for failureClass: CredentialFailureClass?)`

### `shouldFailoverToAlternate(for failureClass: CredentialFailureClass?)`

### `hasPendingInputPreparation(for turnID: VoiceTurnID?)`

### `abandonInputPreparation(turnID: VoiceTurnID)`

The reducer selected the non-hub fallback for this logical turn. Drop only
its pending physical replay so a late socket connect cannot revive audio
that is now owned by the transcription lane.

### `waitUntilActive(timeout: TimeInterval)`

PTT cold-start grace: give an already-warming/reconnecting hub a short chance to
become ready before falling back to the slower transcript cascade.

### `setup()`

### `registerPTTLanguageTestAction()`

Headless E2E for the PTT language path: drives the REAL controller turn flow
(beginTurn → paced feedAudio → commitTurn → turn-done) with a PCM file, so the
early language ID, the provider hint, and the bubble fallback run exactly as a
real hold-to-talk. `omi-ctl action ptt_test_turn pcm=/tmp/q.pcm [timeout=30]`.

### `runWakeWordTurn(_ command: String, isOriginCurrent: @MainActor () -> Bool)`

### `registerRapidPTTBurstTestAction()`

Non-production regression harness for the exact user report: commit several
PTT clips back-to-back without waiting for provider replies, then wait only
for the final reply. Earlier turns must be persisted and included in its context.

### `applyPendingSessionRefreshIfIdle()`

### `refreshVoiceContextAfterPersistenceFence(reason: String)`

Waits for every persistence write visible at the fence, refreshes context,
and retries if either a new turn or a new write appears across an await.
Callers decide when it is safe to release any stronger reconnect gate.

### `resetFailoverForProviderSettingsChange()`

## struct `PhysicalSessionOwnerBinding`

## struct `ExternalRunAuthorityState`

(b) Genuinely local: in-flight begin-external-run Task handle. Kernel owns
the resulting binding; this Task dies with the process and is not rebuilt.

## struct `ExternalRunTerminalizationResult : Sendable`

## enum `ExternalRunBindingResolution : Sendable`

## struct `TrackedExternalRunTerminalization`
