# `LocalEmbeddingService.swift`

<small>`LocalInference/LocalEmbeddingService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/LocalInference/LocalEmbeddingService.swift)</small>

## enum `LocalEmbeddingTask : Sendable`

On-device embedding boundary. Implementations must not use a network provider.

## enum `LocalEmbeddingAssetStatus : String, Sendable, Equatable`

## struct `LocalEmbeddingCapabilities : Sendable`

## protocol `LocalEmbeddingService : Sendable`

### `embed(_ texts: [String], task: LocalEmbeddingTask)`

### `prepareAssets()`

## extension `LocalEmbeddingService`

### `prepareAssets()`

## struct `LocalEmbeddingTimeoutError : Error`

## enum `LocalEmbeddingCallBound`

Race `work` against `Task.sleep(for: budget)` and cancel the loser.

A throwing task group re-awaits every child on exit, so a cancellation-
insensitive engine (NLCE) would still park `LocalEmbeddingIndexer.shared`.
First-wins abandons the straggler after cancelling it, matching
`AsyncFirstResolved`.

## struct `LocalEmbeddingProbe : Sendable, Equatable`

### `permits(_ engine: any LocalEmbeddingService, budget: Duration)`
