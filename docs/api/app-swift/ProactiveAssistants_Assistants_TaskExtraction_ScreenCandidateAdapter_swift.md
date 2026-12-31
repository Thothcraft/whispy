# `ScreenCandidateAdapter.swift`

<small>`ProactiveAssistants/Assistants/TaskExtraction/ScreenCandidateAdapter.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/TaskExtraction/ScreenCandidateAdapter.swift)</small>

## enum `ScreenCandidateReconciliation`

## enum `ScreenCaptureOutcome : String, Codable`

## struct `ScreenCaptureFacts : Codable, Equatable`

## enum `ScreenCapturePolicy`

## enum `TaskCaptureModePolicy`

## enum `TaskLegacyEffect : CaseIterable`

## struct `TaskLegacyEffectGate : Sendable`

### `isAllowed(_ effect: TaskLegacyEffect)`

## extension `OmiAPI .CandidateCreate: @unchecked Sendable`

`CandidateCreate` is a generated Codable model (value type) that is only
forwarded to `APIClient` for serialization, never mutated concurrently.
The `@unchecked Sendable` conformance lets it cross the `APIClient` actor
boundary from the (non-isolated) adapter.

## struct `ScreenCandidateDecision`

## struct `CanonicalScreenCandidateState : @unchecked Sendable`

## protocol `CanonicalScreenCandidateClient`

## struct `APICanonicalScreenCandidateClient : CanonicalScreenCandidateClient`

## struct `CanonicalScreenCandidateDelivery`

## enum `CandidateOutboxRetryPolicy`

Retry classification for canonical capture outbox delivery failures.

Transport failures and server-side conditions (5xx, 401 auth refresh, 409
generation mismatch, 429 throttling) are transient: the same payload can
succeed later, so the outbox row must stay retryable. Validation-class
rejections (400/413/415/422) are deterministic — the payload itself can
never succeed — so retrying them forever only wedges the queue behind
permanently rejected rows.

## enum `ScreenCandidateAdapter`
