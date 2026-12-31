# `OwnedRunLoopTimer.swift`

<small>`MainWindow/Components/OwnedRunLoopTimer.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Components/OwnedRunLoopTimer.swift)</small>

## class `OwnedRunLoopTimer`

The run loop retains a scheduled timer, so releasing its feature owner is
insufficient. This token owns invalidation even when explicit stop is missed.
Keep callbacks weakly bound to the feature owner to avoid a retain cycle.

### `cancel()`
