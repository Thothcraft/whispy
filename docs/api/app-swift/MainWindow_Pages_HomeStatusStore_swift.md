# `HomeStatusStore.swift`

<small>`MainWindow/Pages/HomeStatusStore.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/HomeStatusStore.swift)</small>

## extension `Notification .Name`

## enum `HomeKnowledgeCountInvalidation`

## struct `HomeKnowledgeCounts : Equatable, Sendable`

## struct `HomeStatusLoader`

## class `HomeStatusStore : ObservableObject`

### `refreshIfNeeded(force: Bool = false, now: Date = Date())`

### `resetSessionState()`

### `databaseDidBecomeReady()`

The Rewind database has opened for the current owner. Load the local
screenshot metric immediately instead of waiting for the Home refresh
cooldown after a pre-startup refresh skipped it.
