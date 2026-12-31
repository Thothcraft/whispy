# `MemoriesViewModel+CacheMaintenance.swift`

<small>`MainWindow/Pages/MemoriesViewModel+CacheMaintenance.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/MemoriesViewModel+CacheMaintenance.swift)</small>

## extension `MemoriesViewModel`

### `purgeStaleLocalOnlyMemoriesIfNeeded()`

Give stranded local-only rows a bounded fate: purge them once per launch
per user, next to the reconcile. See
`MemoryStorage.purgeStaleLocalOnlyMemories(olderThan:now:)` for why rows
younger than the bound are kept.
