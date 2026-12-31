# `MemoryAtlasSnapshotCache.swift`

<small>`MainWindow/Pages/MemoryGraph/MemoryAtlasSnapshotCache.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/MemoryGraph/MemoryAtlasSnapshotCache.swift)</small>

## class `MemoryAtlasSnapshotCache : @unchecked Sendable`

Memoizes the atlas layout across view reconstructions.

`CanonicalMemoryAtlasSurface` builds its snapshot in `init`, which SwiftUI
re-runs whenever the parent re-renders. That was affordable when placement
was a closed-form function of type and rank; relaxing a thousand-entity
graph is not, and recomputing it would also make the map visibly reshuffle
for no reason the user caused.

The key is the graph's content, so a snapshot is reused exactly when it
would have been recomputed identically, and dropped the moment the graph
actually changes.

### `snapshot(for graph: KnowledgeGraphResponse, userName: String?)`

### `resetForTesting()`

Tests share a process, so a stale entry from one case would otherwise
satisfy the next.

## struct `Key : Hashable`
