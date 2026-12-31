# `AnalyticsManager+ConversationProcessing.swift`

<small>`AnalyticsManager+ConversationProcessing.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AnalyticsManager+ConversationProcessing.swift)</small>

## extension `AnalyticsManager`

Processing-row telemetry. The 2/10-minute thresholds on the row are a
guess until these two events give them a measured distribution.

### `conversationProcessingCompleted(conversationId: String, elapsedSeconds: Int, outcome: String)`

Elapsed time from recording end to a terminal status, observed by the
client. This is the number the processing-row thresholds are tuned from.

### `conversationProcessingStalled(conversationId: String, elapsedSeconds: Int)`

Fired once per conversation when the row crosses the stalled threshold.
