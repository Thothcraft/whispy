# `ListenClientState.swift`

<small>`AppState/ListenClientState.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AppState/ListenClientState.swift)</small>

## class `ListenClientState : ObservableObject`

### `reportSurface(heartbeat: Bool = false)`

### `waitForSurfaceReportsForTest()`

### `setForeground(_ value: Bool)`

### `setSurface(_ id: UUID, visible: Bool)`

## struct `Snapshot : Equatable, Sendable`

## extension `View`

### `reportsLiveTranscriptVisibility()`

Count this view as a visible live transcript for `/v4/listen` client_state reporting.

## Functions

### `body(content: Content)`
