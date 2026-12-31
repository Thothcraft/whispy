# `ChatDailySummaryCoordinator.swift`

<small>`MainWindow/Dashboard/ChatDailySummaryCoordinator.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Dashboard/ChatDailySummaryCoordinator.swift)</small>

## class `ChatDailySummaryCoordinator : ObservableObject`

### `activate()`

Called by the card when it mounts. Registers the cadence observers once and takes the first
read. Refreshing on mount is the launch trigger: Chat is what both shells open on.

### `refreshIfNeeded()`

Owner-gated. A signed-out or mid-transition process must never fetch, because the record it
would get back belongs to whoever the runtime settles on next.

### `refresh()`

Bypasses the throttle: the day changed, or the Mac woke into a new day, and the summary the
card is showing is now about a day that is over.

### `noteChatCleared()`

Chat was cleared. Take the card with it.

Recording the id rather than a flag is what lets tomorrow's summary come
back on its own: the card is withdrawn only while the summary on hand is
the one that was on screen when the reader cleared.
