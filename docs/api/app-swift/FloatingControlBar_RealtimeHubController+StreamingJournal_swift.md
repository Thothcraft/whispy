# `RealtimeHubController+StreamingJournal.swift`

<small>`FloatingControlBar/RealtimeHubController+StreamingJournal.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/RealtimeHubController+StreamingJournal.swift)</small>

## extension `RealtimeHubController`

### `beginStreamingRealtimeProjectionIfNeeded()`

Starts the shared journal stream only after both sides have meaningful text.

### `scheduleStreamingRealtimeProjectionFlush(continuityKey: String)`

Coalesces transcript deltas so audio frames do not each create a revision.

### `enqueueStreamingRealtimeProjectionUpdate(continuityKey: String, assistantText: String)`

### `cancelStreamingJournalWrites()`

### `awaitTurnPersistenceFence()`

## struct `AcceptedSpawnJournalReceipt`
