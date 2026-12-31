# `storage_sync.dart`

<small>`services/wals/storage_sync.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/storage_sync.dart)</small>

## class `StorageSyncImpl implements StorageSync`

Offline storage sync for new multi-file firmware protocol (CMD_LIST_FILES 0x10,
CMD_READ_FILE 0x11, CMD_DELETE_FILE 0x12). Downloads individual files from
device LittleFS storage to phone, then hands them to LocalWalSync for upload.

Closely follows the proven BLE sync pattern from PR #5905's sdcard_wal_sync changes.

### `setLocalSync(LocalWalSync localSync)`

### `setDevice(BtDevice? device)`

### `cancelSync()`

### `_requestFirmwareStopSync()`

### `_resetSyncState()`

### `_updateSpeed(int newBytes)`

### `hasFilesToSync()`

### `getMissingWals()`

### `refreshWalsFromDevice()`

Discover files on device via BLE. Must be called BEFORE syncAll() to populate _wals.
Sends STOP command and subscribes to data characteristic — never call during an active sync.

### `deleteWal(Wal wal)`

### `_previousDeviceWalIds(WalStatus status)`

Cached rows of [status] recorded by a device other than the connected
one. setDevice swaps the device without clearing cached rows, and a
refresh that fails before listing keeps them, so after a pendant switch
these rows' file indexes name the NEW pendant's files. Deletes must
never see them; the rows drop locally instead (their audio still lives
on their own device and re-lists when that device reconnects).

### `deleteAllSyncedWals()`

### `deleteAllPendingWals()`

### `_logStaleRowsDropped(String cleared, int count)`

### `_logNeverAttemptedClear(String event, List<Wal> intended, Set<String> attempted)`

### `start()`

### `stop()`

### `_deleteTransferredFile(Wal wal, List<Wal> remaining)`

Delete the file from device after successful BLE transfer (per PR #5905),
only on the connection that served it, then shift [remaining] down.
Returns whether the device deleted the file.

### `audioReceived()`
