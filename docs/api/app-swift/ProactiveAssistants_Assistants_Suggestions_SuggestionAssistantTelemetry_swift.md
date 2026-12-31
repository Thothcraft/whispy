# `SuggestionAssistantTelemetry.swift`

<small>`ProactiveAssistants/Assistants/Suggestions/SuggestionAssistantTelemetry.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ProactiveAssistants/Assistants/Suggestions/SuggestionAssistantTelemetry.swift)</small>

## enum `SuggestionAssistantTelemetry`

Closed, privacy-safe funnel telemetry for live suggestions.

These payload builders intentionally accept no prompt, suggestion, memory,
screenshot, app/window, title, or error values. The only correlators are
per-evaluation opaque UUIDs; all remaining dimensions are finite buckets or
counts bounded by the production grounding limits.

## enum `Setting : String, CaseIterable, Sendable`

## enum `GateOutcome : String, CaseIterable, Sendable`

## enum `Model : String, CaseIterable, Sendable`

## enum `ImageWidthBucket : String, CaseIterable, Sendable`

## enum `ImageBytesBucket : String, CaseIterable, Sendable`

## enum `LatencyBucket : String, CaseIterable, Sendable`

## enum `EvaluationFailureReason : String, CaseIterable, Sendable`

Closed failure class for `Suggestion Assistant Evaluation Failed`.
Raw error strings, URLs, and user content are never accepted.

## enum `DeliveryOutcome : String, CaseIterable, Sendable`

Terminal state after a decoded model yield asks to interrupt the user.
`delivered` is emitted only after the floating bar presents the card;
the existing `Notification Sent` event shares the same presentation point.

## struct `Identity : Equatable, Sendable`

One evaluation produces at most one suggestion. Separate UUIDs preserve
a future one-to-many evolution without tying either identifier to content.

### `withSuggestion()`

## struct `NotificationIdentity : Equatable, Sendable`

The only metadata a suggestion is allowed to add to existing notification
events. It deliberately cannot hold a title/message/context string.

## struct `EvaluationShape : Equatable, Sendable`
