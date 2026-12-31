# `WifiSyncService.swift`

<small>`WAL/WifiSyncService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/WAL/WifiSyncService.swift)</small>

## class `WifiSyncService : ObservableObject`

### `isWifiSyncSupported()`

Check if device supports WiFi sync

### `stopSync()`

Stop WiFi sync

### `finishSyncForTesting(wal: WALEntry, frames: [Data], downloadedBytes: Int)`

Test seam: exercise finishSync without a live device/TCP session.

## enum `WifiSyncServiceError : LocalizedError`
