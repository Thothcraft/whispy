# `MemoryAtlasPlayback.swift`

<small>`MainWindow/Pages/MemoryGraph/MemoryAtlasPlayback.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/MemoryGraph/MemoryAtlasPlayback.swift)</small>

## enum `MemoryAtlasPlayback`

How the Brain Map grows over time.

Calendar time is a poor playback axis: years of silence between clusters
make replay pause on an almost-empty map. Missing `created_at` values also
decode as the Unix epoch, which used to pin the left of the scrubber at
1969. Playback therefore compresses long quiet stretches, ignores epoch
placeholders, and still spends extra time inside dense imports so they do
not appear as one burst.

## struct `MemoryAtlasTimeline : Equatable`

The time axis behind the atlas. Built from entity `createdAt` timestamps so
the user can scrub — or watch — their memory come into being. Playback is
density-aware: a tight imported/backfilled cluster is expanded into a short,
deterministic sequence instead of appearing as one unreadable burst. Dates
shown to the user always remain the original dates from memory data.

### `date(atFraction fraction: Double)`

### `fraction(for date: Date)`

### `isVisible(nodeID: String, at fraction: Double)`

### `visibleNodeCount(at fraction: Double)`

### `spawnProgress(nodeID: String, at fraction: Double)`

## struct `Entry : Equatable`
