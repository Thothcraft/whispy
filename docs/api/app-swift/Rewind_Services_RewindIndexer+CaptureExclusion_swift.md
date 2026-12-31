# `RewindIndexer+CaptureExclusion.swift`

<small>`Rewind/Services/RewindIndexer+CaptureExclusion.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Rewind/Services/RewindIndexer+CaptureExclusion.swift)</small>

## enum `RewindCaptureOwnerTransitionLease`

Converts a commit-lease result that was superseded by a queued owner
transition into a capture-exclusion error so callers discard encoded bytes
instead of publishing them into the next owner's session.

## extension `RewindIndexer`

### `retryPendingExcludedVideoChunkCleanups()`

Reconcile finalized chunks left by an excluded frame when a prior file
delete failed. The owner-scoped journal is cleared only after both the DB
tombstone and filesystem delete succeed.

### `discardAbandonedVideoChunkIfNeeded(_ error: Error)`
