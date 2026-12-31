# `RealtimeScreenEvidence.swift`

<small>`FloatingControlBar/RealtimeScreenEvidence.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/RealtimeScreenEvidence.swift)</small>

## enum `RealtimeScreenEvidenceTarget : String, Equatable, Sendable`

The in-memory, single-turn source of truth for a PTT current-screen answer.

Pixels are captured before Omi expands its overlay, keyed to the current voice turn,
and never persisted into Rewind, the kernel context, or app logs. The provider only
receives the JPEG through the kernel-authorized `screenshot` tool result.

## enum `RealtimeScreenEvidenceCaptureFailure : String, CaseIterable, Equatable, Sendable`

A physical capture failure that the realtime tool and local spoken fallback can explain
without treating a missing image as visual evidence (for example, a black screen).

## struct `RealtimeScreenEvidenceDescriptor : Equatable, Sendable`

## struct `RealtimeScreenEvidence`

## struct `RealtimeScreenEvidenceAttachment`

The provider-facing form retains only the opaque evidence descriptor and the exact JPEG
captured at PTT-down. It cannot trigger another physical capture.

## enum `RealtimeScreenEvidenceFreshnessPolicy`

A PTT-down image is current-screen authority only for a short, bounded interval. Freshness
is checked at the physical-capture → provider-transport boundary: after the exact immutable
JPEG is locally enqueued while fresh, provider reasoning latency cannot retroactively turn
that already-authorized image into a different screen observation.

## enum `RealtimeScreenEvidenceProtocolPolicy`

The report half of an already-admitted screen protocol has its own bounded deadline. This is
intentionally separate from capture freshness: the provider must be given time to inspect the
JPEG that was dispatched while fresh, but a missing report still cannot hold a PTT turn open.

## class `RealtimeScreenEvidenceReadiness : @unchecked Sendable`

Bridges the post-capture JPEG worker to an authorized tool call without blocking the
main PTT path. CGImage is immutable/CoreGraphics-owned; access to the result itself is
serialized by the lock and semaphore.

### `resolve(_ evidence: RealtimeScreenEvidence)`

### `wait(timeout: TimeInterval)`

## enum `RealtimeScreenGroundingState : Equatable`

## enum `RealtimeScreenEvidenceProtocolCompletion : String, Equatable, Sendable`

Screen-evidence completion must never silently leave the reducer-owned screenshot tool
pending. Keep each fail-closed reason typed so the live PTT probe can distinguish a provider
stall from an ownership or reducer transition failure without exposing user content.

## struct `RealtimeScreenScreenshotRequest : Equatable`

A screenshot request belongs to one provider response and one tool epoch. The model never
supplies this authority: it is minted after reducer admission and checked again after every
asynchronous boundary.

## struct `RealtimeScreenObservationReceipt : Equatable`

This is a local transport-enqueue receipt, not a provider delivery acknowledgement. It proves
that the session accepted the matching JPEG function-result wire for this exact active turn; a
report cannot use model-supplied ids or application labels to recreate that authority.

## enum `RealtimeScreenReportDecision : Equatable`

## enum `RealtimeScreenTransportEnqueueDecision : Equatable`

Transport enqueue is the first of two freshness boundaries. Keep expiry distinct from an
ownership mismatch so the current turn fails closed immediately, while a stale callback from
an old turn stays a no-op.

## enum `RealtimeScreenTransportNotAdmittedOutcome : Equatable`

What a `.notAdmitted` transport receipt means for the protocol that is currently open.

## enum `RealtimeScreenEvidenceToolExecutionPolicy`

A suspended screenshot tool execution may resume after a barge-in. A stale execution is
allowed to fail its provider request, but it must never mutate or speak into the replacement
turn. Keep the admission rule pure so this cancellation boundary has a direct regression.

## enum `RealtimeScreenEvidenceFailureDisposition : Equatable`

Pure policy for locally enforcing current-screen provenance. The model may propose a
screen observation, but it cannot make one user-visible until this policy validates it.

## enum `RealtimeScreenGroundingPolicy`

## enum `RealtimeScreenEvidenceCapture`

Captures the display containing the frontmost window at PTT-down. We intentionally do not
select the display under the mouse: that is unrelated to the window the user is speaking
about on a multi-display desktop.
