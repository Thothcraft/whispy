# `RewindFrameLoader.swift`

<small>`Chat/RewindFrameLoader.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/Chat/RewindFrameLoader.swift)</small>

## struct `LoadedRewindFrame : Equatable`

A Rewind frame with its bytes loaded, ready to hand to a model request or
stage as a chat attachment.

## class `RewindFrameLoader`

### `storeSummonBoundary(_ frame: LoadedRewindFrame, ownerID: String? = RuntimeOwnerIdentity.currentOwnerId())`

### `currentSummonBoundary()`

### `isAttachable(_ screenshot: Screenshot, activeChunkPath: String?)`

Whether a row may ever be surfaced: not Omi itself, not a capture-excluded
app (privacy — exclusion is not retroactive), and not a frame inside the
video chunk still being written.

### `attachableRows(limit: Int)`

Newest-first attachable rows, metadata only — no decode. Cheap enough to
consult per send for a staleness decision, and the picker's row source.

### `latestAttachableRow(limit: Int = 25)`

The newest attachable row, metadata only.

### `loadData(for row: Screenshot)`

Bytes for a row the user picked.

The decode suspends, and exclusion is re-applied at read time because it
is not retroactive in the store — so the row must still be attachable
*after* the bytes arrive, not just when the caller picked it. A row whose
app the user excluded (or whose chunk became active) while the decode ran
yields no pixels.

## struct `Environment : Sendable`
