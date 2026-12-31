# `LocalEmbeddingIndexer.swift`

<small>`Rewind/Services/LocalEmbeddingIndexer.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Services/LocalEmbeddingIndexer.swift)</small>

## actor `LocalEmbeddingIndexer`

Indexes screenshots, transcript chunks, and memories into local_embeddings.
Capture never waits on this path. Backfill is AC-bounded like OCR embeddings.

### `setRuntimeForTesting(_ runtime: LocalEmbeddingRuntime)`

### `drainForTesting()`

### `awaitDetachedForTesting()`

### `indexFinalizedSession(sessionId: Int64, owner: RewindCaptureOwnerSnapshot? = nil)`

### `indexMemory(id: Int64, content: String, owner: RewindCaptureOwnerSnapshot? = nil)`

### `indexMemories(_ items: [(Int64, String)], owner: RewindCaptureOwnerSnapshot? = nil)`

### `backfillIfNeeded()`

## Functions

### `add(_ id: UUID, _ task: Task<Void, Never>)`

### `remove(_ id: UUID)`

### `takeAll()`
