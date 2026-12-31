# `CursorScreenTracker.swift`

<small>`FloatingControlBar/CursorScreenTracker.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/FloatingControlBar/CursorScreenTracker.swift)</small>

## class `CursorScreenTracker`

### `start(onTick: @escaping @MainActor () -> Void)`

Adopts `onTick` as the poll body and arms for the current layout.

### `sync()`

Re-decides whether the poll should be running. Idempotent: re-arming an already-armed tracker
keeps the existing timer rather than stacking a second one.
