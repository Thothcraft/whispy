# `ViewModelContainer.swift`

<small>`ViewModelContainer.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/ViewModelContainer.swift)</small>

## class `ViewModelContainer : ObservableObject`

### `loadAllData()`

Load critical startup data, then stage warmup work after the first usable window.

### `resetStartupState()`

### `retryDatabaseInit()`

Retry database initialization and schedule the normal staged startup warmup.
