# `LocalProjectionFinalization.swift`

<small>`LocalInference/LocalProjectionFinalization.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/LocalInference/LocalProjectionFinalization.swift)</small>

## protocol `ConversationSummarizing : Sendable`

Summarizer seam used by conversation-end attach. Production is
`ConversationChunkSummarizer`; tests inject a counter or fixture.

### `peekStored(sessionId: Int64)`

## extension `ConversationChunkSummarizer : ConversationSummarizing`

### `peekStored(sessionId: Int64)`

## enum `LocalProjectionFinalization`

When S11 attaches the S10 stored `client_processing` blob.

Attach only when funded processing is known unavailable. Unknown funding
and BYOK leave the decision to the server. Thermal
`.serious+` defers generation but will send a hash-matching stored
blob so a retry does not drop a finished local summary.

## enum `Decision : Equatable, Sendable`

## extension `APIClient .UploadSegment`
