# `ConversationChunkSummarizer.swift`

<small>`LocalInference/ConversationChunkSummarizer.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/LocalInference/ConversationChunkSummarizer.swift)</small>

## struct `ConversationChunkSummarizer : Sendable`

Chunk-map-reduce summarizer over local GRDB segments (S10).

Window-agnostic: the selected engine reports `contextWindowTokens`. A
single-chunk transcript skips the map pass. Fail-closed through
`LocalInferenceRuntime` — never a cloud LLM. A stored projection whose
`transcript_sha256` still matches is returned as-is; retry never regenerates.

### `flush()`
