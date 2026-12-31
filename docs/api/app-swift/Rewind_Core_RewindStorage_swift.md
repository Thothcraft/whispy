# `RewindStorage.swift`

<small>`Rewind/Core/RewindStorage.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/RewindStorage.swift)</small>

## struct `RewindVideoFrameCenterPixel : Equatable, Sendable`

A Sendable inspection sample for a decoded video frame. This lets callers
verify video readback without moving AppKit's non-Sendable `NSImage` outside
`RewindStorage`'s actor.

## actor `RewindStorage`

File storage manager for Rewind screenshots

### `reset()`

Reset storage state (called on user switch / sign-out)

### `resetForOwnerTransition()`

The throwing owner-transition boundary. A marker-write failure may leave
the old writer live, so callers changing the effective owner must stop
before publishing new defaults when the DB-first fallback also fails.

### `initialize()`

Initialize the storage directories

### `getVideosDirectory()`

Get the videos directory URL for external use

### `saveScreenshot(jpegData: Data, timestamp: Date)`

Save JPEG data to disk and return the relative path

### `saveLiveScreenshot(jpegData: Data, timestamp: Date)`

Save a JPEG for a frame whose video chunk has not finalized yet; returns the relative path.

### `loadScreenshot(relativePath: String)`

Load image data from a relative path

### `getScreenshotURL(relativePath: String)`

Get the full URL for a screenshot

### `loadScreenshotImage(relativePath: String)`

### `videoFrame(videoPath: String, frameOffset: Int)`

Load a frame from a video chunk in the form that may leave this actor.

### `videoFrameCenterPixel(videoPath: String, frameOffset: Int)`

Read the decoded frame's center pixel without sending an AppKit image
across the storage actor boundary. This is useful for deterministic local
diagnostics and gauntlets that only need to inspect the decoded output.

### `loadScreenshotThumbnail(for screenshot: Screenshot, maxPixelSize: Int)`

### `loadScreenshotData(for screenshot: Screenshot)`

Get raw image data for a screenshot (for OCR processing)

### `clearCache()`

Clear the frame cache, and close the reader parked on the last chunk decoded from. The cursor
holds an open file handle for a specific owner's chunk, so it must not outlive their data.

### `isChunkCorrupted(_ videoPath: String)`

Check if a video chunk is known to be corrupted

### `markChunkAsCorrupted(_ videoPath: String)`

Mark a video chunk as corrupted (called when corruption is detected)

### `cleanupCorruptedChunk(_ videoPath: String, deleteFile: Bool = true)`

Clean up a corrupted video chunk - deletes DB entries and optionally the file
Returns the number of deleted database records

### `reconcileAbandonedVideoChunks()`

Reconcile every durable cancellation marker for the current owner. The
marker is removed only after the tombstone/row deletion and file deletion
both succeed; repeating the operation is therefore safe after a restart.

### `recoverAfterMarkerWriteFailure(reservation: RewindVideoChunkReservation)`

Marker creation can fail (for example, transient disk exhaustion). The
owner-transition fallback tombstones the old path first, then cancels only
that still-current writer and removes the file before retargeting storage.

### `recoverAbandonedVideoChunkIfNeeded(_ error: Error)`

Shared recovery classifier for every producer path, including indexer
frame processing, explicit flush, and the encoder's staleness timer.

### `flushCurrentVideoChunk()`

Finalize the active encoder generation and reconcile any durable
abandonment marker before returning an error to non-indexer callers.

### `setAbandonedChunkCleanupFailuresForTesting(_ failures: Int)`

### `setAbandonedChunkDatabaseFailuresForTesting(_ failures: Int)`

### `abandonedVideoChunkMarkerCountForTesting()`

### `clearVolatileConfigurationForProcessRestartTesting()`

Models a process relaunch after the sidecar was durably written but before
any in-process DB reconciliation ran. Tests seed the marker and live rows,
clear only volatile configuration, then exercise normal initialization.

### `getCorruptedChunks()`

Get all currently known corrupted chunks

### `deleteScreenshot(relativePath: String)`

Delete a screenshot file

### `deleteScreenshots(relativePaths: [String])`

Delete multiple screenshots

### `deleteVideoChunk(relativePath: String)`

Delete a video chunk file

### `deleteVideoChunks(relativePaths: [String])`

Delete multiple video chunks

### `cleanupEmptyDirectories()`

Delete empty day directories in both Screenshots and Videos folders.

The active video path is claimed before `VideoChunkEncoder` creates its
day directory, then read under that same directory-mutation lock below.
This keeps cleanup from observing a stale nil and deleting the empty day
directory during the first-frame writer startup interval.

### `deleteOldScreenshots(olderThanDays days: Int)`

Delete screenshots older than the specified number of days

### `getTotalStorageSize()`

### `getAllVideoChunks()`

Get all video chunk files for database rebuild
Returns info about each video chunk including path and filename
