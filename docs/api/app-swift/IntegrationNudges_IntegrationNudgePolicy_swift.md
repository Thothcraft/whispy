# `IntegrationNudgePolicy.swift`

<small>`IntegrationNudges/IntegrationNudgePolicy.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/IntegrationNudges/IntegrationNudgePolicy.swift)</small>

## enum `IntegrationNudgePolicy`

Pure, synchronous decision layer for proactive integration nudges.

A nudge fires when the user brings an app to the front that Omi has an
integration for and has not connected yet. The value of that nudge decays
fast: the first one is useful, the fourth is nagging. Every suppression rule
below exists to bound that, and lives here — not in the service — so the
nagging behavior is testable without a window server, a signed-in session, or
a notification center.

The decision is deliberately total: every call returns either `.deliver` or a
named `.suppress` reason, so telemetry can report *why* a nudge did not fire
without the service re-deriving it.

## enum `Suppression : String, Equatable, CaseIterable`

Why a candidate nudge was not delivered. Closed set — this is also the
bounded `suppression_reason` telemetry dimension, so every case must be a
state the policy can actually reach.

## enum `Decision : Equatable`

## struct `ConnectorState : Equatable`

Per-integration nudge history. Persisted by ``IntegrationNudgeStore``.

## struct `Input : Equatable`

Everything the decision depends on, gathered by the caller so the policy
itself reads no globals and no clock.
