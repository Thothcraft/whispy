# `RealtimeHubController+PushToTalk.swift`

<small>`FloatingControlBar/RealtimeHubController+PushToTalk.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/RealtimeHubController+PushToTalk.swift)</small>

## extension `RealtimeHubController`

### `resolvedNativeTurnEvidence(for turnID: VoiceTurnID)`

Terminal OCR already bound to this exact owner/turn reservation, if any.
Pending placeholders are not a source body and must not be copied onto a
later producing row as if extraction had finished.

### `retireNativeTurnEvidenceAfterRejectedWrite(turnID: VoiceTurnID)`

The allowed producing write was rejected or the owner is no longer current.
Fence immediately so a late callback cannot invent an admission.

### `fenceNativeTurnEvidence(ownerID: String, continuityKey: String)`

### `beginTurn(turnID requestedTurnID: VoiceTurnID? = nil)`

### `suppressJournalRecoveryAtTurnStart(turnID: VoiceTurnID)`

Arms the suppression at the start of a turn while Silent Type is on. The
delivery close path would only name the turn after it has finished
delivering, but a provider failure during finalization reaches
`captureInterruptedTurnPayloadIfNeeded` earlier — and recovery must find
the receipt already standing, not journal the dictation into the chat.
`commitTurn` ends the suppression for a turn that commits as a question,
whose provider-failure continuity depends on recovery.

### `suppressJournalRecoveryForUnwrittenTurn(turnID: VoiceTurnID)`

Never journal this turn's transcript, on any path: no producing row, and no
interrupted-turn recovery. Used by a Silent Type dictation, which delivered
its text to the focused app and must leave the chat untouched.

### `captureInterruptedTurnPayloadIfNeeded()`

### `feedAudio(_ pcm16k: Data, turnID requestedTurnID: VoiceTurnID? = nil)`

Mic chunk (16 kHz PCM16 mono) → resample to the provider's rate → session.

### `bufferTurnAudio(_ pcm16k: Data)`

Keep a local copy of the turn's audio and kick the early language-ID pass once
~1.5 s has accumulated — it runs WHILE the user is still holding the key, so the
verdict is ready at PTT-up and hinting the provider costs zero perceived latency.
Skipped for single-language users (no identification needed to pick the hint).

### `sendAudio(_ pcm16k: Data, to s: RealtimeHubSession)`

### `commitTurn()`

PTT-up: end the turn; the model now responds (and may call tools).

### `commitClaimedHubInput(turnID: VoiceTurnID)`

Performs the provider side of a physical hub commit after the reducer has
applied its `hubCommitClaimed` state transition. This runs from the
coordinator effect queue, so it cannot observe the stale state that
existed before a nested commit claim was reduced.

### `prepareAcceptedCommit(preservingContextPreparation: Bool = false)`

Prepare local state shared by immediate and deferred hub commits. Screen
pixels are captured only by the kernel-authorized screenshot tool; voice
commits themselves never attach an ambient frame.

### `cancelTurn(turnID requestedTurnID: VoiceTurnID)`
