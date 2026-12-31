# `ring_storage_sync.dart`

<small>`services/wals/ring_storage_sync.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/ring_storage_sync.dart)</small>

## class `_RingPass`

What the reads of one sync pass over the ring share.

### `breakContinuity()`

Records were released without being read, so the next read does not
continue the recording the last one ended in.

## class `RingStorageSyncImpl implements RingStorageSync`

### `setLocalSync(LocalWalSync localSync)`

### `setDevice(BtDevice? device)`

### `cancelSync()`

### `_requestFirmwareStopSync()`

### `_resetSyncState()`

### `_updateSpeed(int newBytes)`

### `hasFilesToSync()`

### `getMissingWals()`

### `refreshWalsFromDevice()`

### `_unreadIsLiveTail(DeviceConnection connection)`

With live persist on, the ring always holds the last seconds the phone is
still proving. Downloading that tail would store a second copy of audio
that arrived live a moment ago, on every sync wake, so it is left to the
live proof to release. See [PendantRingCustody.liveRunCoversUnread].

### `deleteWal(Wal wal)`

### `deleteAllSyncedWals()`

### `deleteAllPendingWals()`

### `_clearRingOnDevice()`

Clear the ring on the device. Returns true only when the device
confirmed the clear; absent device, missing connection, BLE errors, and
a rejected command all return false (fail-closed).

### `start()`

### `stop()`

### `advanceDurablePrefix(String reason)`

### `_custodyAdvance(connection, custodyDeviceId, epoch, proven, ringId))`

### `_readRingRange(_RingPass pass, int readStart, int? packetCount)`

Reads [readStart, readStart + packetCount), or to the write head when
[packetCount] is null, stores it and advances the pendant past it.
Returns the next unread sequence, or null when the range did not complete
(the records already stored stay stored; the pendant keeps the rest).

### `receivedTransferData()`

### `handleNotification(List<int> value)`

### `_confirmWindowReclaim(_RingPass pass, int ringId, int endSeq)`

### `_stopRingTransfer(DeviceConnection connection, int epoch)`

### `_sendRingStop(DeviceConnection connection, int epoch)`
