# `VideoChunkEncoder.swift`

<small>`Rewind/Core/VideoChunkEncoder.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Core/VideoChunkEncoder.swift)</small>

## struct `RewindVideoChunkReservation : Equatable, Sendable`

Identifies one writer's ownership of a video chunk. The generation remains
necessary even though new paths include a unique suffix: older stored paths
and test seams can still use second-granular names.

## struct `RewindAbandonedVideoChunkError : Error, Sendable`

Signals that one exact writer generation was cancelled before it produced a
durable MP4 trailer. The encoder deliberately emits this ownership token
instead of reaching into persistence: the indexer/storage boundary owns the
corresponding database and filesystem recovery.

## struct `RewindAbandonedVideoChunkMarkerWriteError : Error, Sendable`

A marker could not be persisted before a writer needed cancellation. The
storage owner must use its DB-first fallback before it force-cancels this
exact reservation.

## enum `RewindVideoChunkCancellationResult : Sendable`

## struct `RewindVideoChunkLifecycle : Equatable, Sendable`

Actor-local ownership for the currently installed video writer.

A finalizer captures the reservation before awaiting AVFoundation. Its later
cleanup may only clear that exact reservation, never a replacement writer.

### `owns(_ reservation: RewindVideoChunkReservation)`

### `isWriting(_ reservation: RewindVideoChunkReservation)`

## actor `VideoChunkEncoder`

Encodes screenshot frames into H.265 video chunks using VideoToolbox for efficient storage.

### `initialize(videosDirectory: URL)`

Initialize the encoder with the videos directory

### `videosDirectoryForTesting()`

### `setAppendFailureAfterSuccessfulFramesForTesting(_ successfulFrames: Int?)`

### `setAbandonmentMarkerWriteFailuresForTesting(_ failures: Int)`

### `setFinishWritingFailuresForTesting(_ failures: Int)`

### `hasFinalizedChunkForDedupe()`

### `addFrame(image: CGImage, timestamp: Date)`

Add a frame to the buffer. Returns encoded info if this frame completed a chunk.

### `flushCurrentChunk()`

Force flush current buffer (app termination, etc.)

### `finalizeStaleChunkForTesting()`

### `cancel()`

### `resetForUserSwitch()`

### `clearConfigurationAfterUserSwitch()`

### `forceCancelAfterStorageFallback(for reservation: RewindVideoChunkReservation)`

This is intentionally only callable by the storage owner after it has
tombstoned the old path in the still-open old-user database.

### `getBufferStatus()`

Get current buffer and lifecycle status for memory diagnostics.

## struct `EncodedFrame : Sendable`

## struct `ChunkFlushResult : Sendable`

## struct `EncoderStatus`

## enum `RewindVideoDirectoryMutation`

Coordinates video-directory mutation and the active writer reservation.
No actor hop or asynchronous work occurs while its lock is held. The
`withLockUnchecked` calls below are confined to this synchronous critical
section, so actor-isolated startup and cleanup closures cannot escape or
suspend while they hold the lock.
