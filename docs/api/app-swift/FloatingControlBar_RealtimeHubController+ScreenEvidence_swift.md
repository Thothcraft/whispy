# `RealtimeHubController+ScreenEvidence.swift`

<small>`FloatingControlBar/RealtimeHubController+ScreenEvidence.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/RealtimeHubController+ScreenEvidence.swift)</small>

## extension `RealtimeHubController`

Owns the turn-scoped visual evidence boundary apart from the realtime transport lifecycle.
Keeping it separate makes its capture → attach → delivery → validation trace independently
reviewable, while the controller remains the sole owner of the voice-turn state machine.

### `installScreenEvidence(_ evidence: RealtimeScreenEvidence)`

Called by PTT-down before Omi expands its overlay. This is the sole visual evidence
candidate for the logical turn; a later provider screenshot request may only transmit
these pixels, never trigger another physical capture.

### `attachTurnScreenFrameIfNeeded(session target: RealtimeHubSession? = nil)`

Every Gemini turn carries the PTT-down frame as in-turn video, so the model sees the
current screen without first deciding to call `screenshot`. The frame rides the open
activity window (the session buffers it until activityStart and drops it at commit), and
is sent once per evidence per physical session so a barge-in replacement gets it again.

### `startScreenEvidenceEncoding(_ evidence: RealtimeScreenEvidence)`

### `resetScreenGrounding(for turnID: VoiceTurnID)`

### `clearScreenGrounding(stage: String? = nil)`

### `expireScreenEvidenceProtocol(turnID: VoiceTurnID, token: VoiceScreenEvidenceProtocolToken)`

The bounded post-transport report deadline is distinct from the five-second capture
freshness gate. Its reducer-issued token makes a delayed callback unable to affect a
replacement turn.

### `automationScreenEvidenceAdmissionLabel()`

Non-production bridge diagnostics deliberately expose state labels and outcome classes
only. They are enough to pinpoint a stuck protocol without logging pixels, app identity,
evidence IDs, transcripts, or model text.

### `automationScreenEvidenceDiagnostics()`

### `automationPTTDiagnostics()`

Typed, bounded PTT state for both the read-only snapshot action and a completed headless
turn. Keeping the fields here prevents the probe from inferring completion from UI copy or
raw logs, and makes a verified screen grounding protocol distinguishable from a generic
chat turn that happens not to have reached provider continuation yet.

### `screenEvidenceForAuthorizedScreenshot()`

A screenshot tool request may arrive while JPEG encoding is still running. The pixels were
already frozen at PTT-down; wait off-main for that one encoder rather than recapturing or
treating an in-flight image as unavailable.
