# `FinalizationRetryPolicy.swift`

<small>`Rewind/Core/FinalizationRetryPolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/FinalizationRetryPolicy.swift)</small>

## enum `FinalizationFailureClass : String, Equatable, Sendable`

How one failed finalization attempt affects a session's retry schedule.

## enum `FinalizationRetryPolicy`

Retry schedule for the canonical conversation finalizer.

`.localSegments` sessions hold the only copy of an on-device transcript, and the backend dedups
`/v1/conversations/from-segments` by `client_conversation_id`, so they retry without a budget at a
capped cadence. Cloud reconciliation keeps its bounded budget plus local fallback.
