# `RewindAbandonedVideoChunkRecovery.swift`

<small>`Rewind/Core/RewindAbandonedVideoChunkRecovery.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/RewindAbandonedVideoChunkRecovery.swift)</small>

## enum `RewindAbandonedVideoChunkJournal`

A durable sidecar journal for chunks whose writer was cancelled before it
could produce a playable MP4 trailer. Markers are intentionally stored
beside the per-user Videos directory so the next startup can finish cleanup
against the same user database.

## struct `MarkerFile : Sendable`

## enum `RewindAbandonedVideoChunkQuarantine`

The tombstone is the database half of abandoned-chunk recovery. It rejects
late OCR/indexing writes after file recovery has removed the chunk.

## extension `RewindDatabase`

### `insertScreenshot(_ screenshot: Screenshot)`

### `abandonVideoChunk(relativePath: String)`
