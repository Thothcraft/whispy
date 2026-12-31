# `AppleNLContextualEmbeddingEngine.swift`

<small>`LocalInference/AppleNLContextualEmbeddingEngine.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/LocalInference/AppleNLContextualEmbeddingEngine.swift)</small>

## actor `AppleNLContextualEmbeddingEngine : LocalEmbeddingService`

Apple on-device contextual embeddings (macOS 14+, OS-managed assets, no download in-app).
NaturalLanguage types stay inside this actor; they are not Sendable.

### `prepareAssets()`

### `embed(_ texts: [String], task: LocalEmbeddingTask)`

## Functions

### `resume(_ continuation: CheckedContinuation<Bool, Never>, _ value: Bool)`
