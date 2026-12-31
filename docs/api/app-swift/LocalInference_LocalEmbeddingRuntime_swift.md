# `LocalEmbeddingRuntime.swift`

<small>`LocalInference/LocalEmbeddingRuntime.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/LocalInference/LocalEmbeddingRuntime.swift)</small>

## struct `LocalEmbeddingRuntime : Sendable`

Kill switch → selected, probed engine → no vectors. No HTTP client or cloud adapter is owned here.

### `selectEngine()`

### `embed(_ texts: [String], task: LocalEmbeddingTask, using engine: any LocalEmbeddingService)`

Also used after selection so an engine failure cannot change the search route to Gemini.

## enum `Selection : Sendable`

## class `LocalEmbeddingFallbackChanges : @unchecked Sendable`

Bounded state only, no query/frame payload or periodic heartbeat.

### `shouldRecord(from: String, reason: String)`
