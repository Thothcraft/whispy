# `LocalEmbeddingProbeCache.swift`

<small>`LocalInference/LocalEmbeddingProbeCache.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/LocalInference/LocalEmbeddingProbeCache.swift)</small>

## actor `LocalEmbeddingProbeCache : Sendable`

In-process probe verdict cache keyed by engine/model plus thermal and kill-switch state.

### `store(_ key: Key, probe: LocalEmbeddingProbe, now: ContinuousClock.Instant)`

### `invalidate()`

## struct `Key : Hashable, Sendable`
