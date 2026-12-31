# `RewindIndexer.swift`

<small>`Rewind/Services/RewindIndexer.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Services/RewindIndexer.swift)</small>

## actor `RewindIndexer`

Coordinates the capture → storage → database → OCR pipeline for Rewind

### `reset()`

Reset the indexer state so it re-initializes on the next frame.
Called during sign-out to avoid stale `isInitialized = true` after the database is closed.

### `suspendForOwnerTransition()`

### `resumeAfterOwnerTransition()`

### `isOwnerTransitionSuspendedForTesting()`

### `initialize()`

Initialize all Rewind services

### `runCleanup()`

Run cleanup to remove old screenshots

### `stop()`

### `backfillUnindexedScreenshots()`

Run OCR on screenshots that were skipped due to battery

### `setupPowerMonitorCallback()`

Set up PowerMonitor callback for OCR backfill on AC reconnect

### `getStats() async -> (total: Int, indexed: Int, storageSize: Int64)`

Get indexer statistics

### `rebuildFromVideoFiles(progressCallback: @escaping (Double) -> Void)`

Rebuild database from existing video files
This scans all video chunks and recreates database entries
- Parameter progressCallback: Called with progress (0.0 to 1.0) as rebuild proceeds

## enum `RewindShutdownFlush`

## enum `RewindChunkExtractionError : Error, Equatable`

## enum `RewindRebuildFailureKind : CaseIterable, Hashable`

## struct `RewindRebuildFailureSummary`

Fixed-cardinality failure accounting for a best-effort rebuild. The thrown
summary never grows with the number of chunks and never includes paths or raw
error payloads; detailed per-chunk diagnostics remain in the local log.

## Functions

### `setFlushed(_ value: Bool)`
