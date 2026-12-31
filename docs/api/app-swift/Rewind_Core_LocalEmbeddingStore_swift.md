# `LocalEmbeddingStore.swift`

<small>`Rewind/Core/LocalEmbeddingStore.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/LocalEmbeddingStore.swift)</small>

## enum `LocalEmbeddingSourceKind : String, Sendable`

## struct `LocalEmbeddingCandidate : Sendable`

## struct `LocalEmbeddingDocument : Sendable`

## enum `LocalEmbeddingStoreError : Error`

## struct `LocalEmbeddingStore : Sendable`

Bound to one owner's pool, never resolved again after an asynchronous embedding call.

### `screenshotsNeedingEmbedding(modelID: String, olderThan cutoff: Date, limit: Int = 100)`

### `upsertTranscriptChunks(_ chunks: [TranscriptChunkRecord], authorization: LocalMutationAuthorization)`

### `transcriptChunkPreviews(ids: [Int64], limit: Int = 50) throws -> [Int64: (text: String, startedAt: Date)`

### `sessionsNeedingTranscriptChunks(limit: Int = 20)`

### `appendUnique(_ ids: [Int64])`

### `memoriesNeedingEmbedding(modelID: String, limit: Int = 100) throws -> [(id: Int64, content: String)`

### `transcriptChunksNeedingEmbedding(modelID: String, limit: Int = 100)`

## extension `RewindDatabase`

### `localEmbeddingStore(owner: RewindCaptureOwnerSnapshot)`
