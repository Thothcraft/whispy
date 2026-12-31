# `ConversationProcessingProgress.swift`

<small>`ConversationProcessingProgress.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ConversationProcessingProgress.swift)</small>

## enum `ConversationProcessingPhase : Equatable`

Where a still-processing conversation sits on the clock. The pipeline has
no honest denominator for a percentage, so the UI communicates the only
thing it can observe: how long the wait has already lasted.

## enum `ConversationProcessingProgress`

Pure, clock-injected rules for the processing row. Thresholds are a
starting point; `Conversation Processing Completed` telemetry records the
measured elapsed time so they can be re-set from a real p95.
