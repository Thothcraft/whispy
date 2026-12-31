# `ChatFirstAnalytics.swift`

<small>`Chat/ChatFirstAnalytics.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/ChatFirstAnalytics.swift)</small>

## enum `ChatFirstAnalyticsEvent : Equatable, Sendable`

Closed, content-free analytics schema for the universal Chat-first
experience. The associated values are all finite enums or bounded numeric
buckets: callers cannot put titles, entity IDs, question answers, URLs,
prompts, transcripts, or raw errors into a payload.

## enum `Route : String, CaseIterable, Sendable`

## enum `RouteOrigin : String, CaseIterable, Sendable`

## enum `RichBlockKind : String, CaseIterable, Sendable`

## enum `RichBlockOutcome : String, CaseIterable, Sendable`

## enum `RichBlockAction : String, CaseIterable, Sendable`

## enum `QuestionLifecycle : String, CaseIterable, Sendable`

## enum `TaskMutationLifecycle : String, CaseIterable, Sendable`

## enum `TaskMutation : String, CaseIterable, Sendable`

## enum `CapabilityOutcome : String, CaseIterable, Sendable`

## enum `CapabilityGenerationBucket : String, CaseIterable, Sendable`

## enum `CapabilityErrorClass : String, CaseIterable, Sendable`

## struct `ChatFirstAnalyticsPayload`

The only map accepted by `AnalyticsManager` for Chat-first events. String
keys are private to this mapper and values come exclusively from the enums
above, so a UI cannot accidentally widen the event contract with free text.

## extension `ChatFirstAnalyticsEvent`

## enum `ChatFirstTaskMutationTelemetry`

Converts the existing owner-safe task result into the only terminal shape
Chat-first may record. It deliberately collapses transport and owner detail.
