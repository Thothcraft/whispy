# `StorageSyncService.swift`

<small>`WAL/StorageSyncService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/WAL/StorageSyncService.swift)</small>

## protocol `StorageSyncTransport : AnyObject`

### `getStorageList()`

Get list of storage files/lengths (total bytes, current offset).

### `writeToStorage(fileNum: Int, command: Int, offset: Int)`

Write command to storage.

### `getStorageStream()`

Get a stream of storage data.

## class `StorageSyncService : ObservableObject`

### `checkForStorageData() async -> (totalBytes: Int, currentOffset: Int)`

Check if device has data to sync

### `startSync(device: BtDevice, codec: String)`

Start syncing from device storage

### `stopSync()`

Stop current sync

### `clearDeviceStorage()`

Clear device storage after successful sync

## enum `StorageSyncError : LocalizedError`
