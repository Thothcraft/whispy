# `sdcard_wal_sync.dart`

<small>`services/wals/sdcard_wal_sync.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/sdcard_wal_sync.dart)</small>

## class `SDCardWalSyncImpl implements SDCardWalSync`

### `_handleReadRejection(List<int> value, Completer<bool> completer)`

Fail rejected commands before treating any bytes as audio or arming a stall timer.

### `replaceTimer(Timer? previous, Duration duration, void Function() onFire)`

### `parseLegacyPacketFrame(List<int> value)`

### `_supportsTimestampMarkers()`

### `setLocalSync(LocalWalSync localSync)`

### `cancelSync()`

### `_resetSyncState()`

### `_updateSpeed(int bytesDownloaded)`

### `_getAudioCodec(String deviceId)`

### `_getStorageList(String deviceId)`

### `deleteWal(Wal wal)`

### `_deleteOnDevice(Wal wal)`

Send the delete command for [wal] and verify it took effect: read the
storage list back and require totalBytes to have dropped below the
wal's discovered size. `writeToStorage` returning true only means the
BLE write was accepted — the readback is what proves the audio is gone.
An empty readback is ambiguous (no connection vs. empty card) and
counts as unconfirmed.

### `_getMissingWals()`

### `getMissingWals()`

### `start()`

### `stop()`

### `_writeToStorage(String deviceId, int numFile, int command, int offset)`

### `_flushToDisk(Wal wal, List<List<int>> chunk, int timerStart)`

### `_syncWal(final Wal wal, Function(int offset, double speedKBps)? updates)`

### `setDevice(BtDevice? device)`

### `deleteAllSyncedWals()`

### `deleteAllPendingWals()`
