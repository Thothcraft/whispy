# `device_connection.dart`

<small>`services/devices/connectors/device_connection.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/devices/connectors/device_connection.dart)</small>

## enum `OfflineStorageCapability`

## class `StorageStatus`

Status of the device's offline storage (new multi-file firmware protocol).

## class `StorageFileInfo`

Info about a single audio file on the device's offline storage.

## class `RingStatus`

Status of the device's ring-buffer storage (firmware 3.0.20+).
Returned by a 16-byte read of the status characteristic — four uint32 LE fields.

## class `RingInfo`

Ring-buffer info returned via NOTIFY_INFO (0x02) on the control characteristic.

## class `RingCommandAck`

## class `DeviceConnectionFactory`

### `create(BtDevice device)`

## class `DeviceConnectionException implements Exception`

## class `DeviceConnectionTimeoutException extends DeviceConnectionException`

## class `DeviceConnection`

### `onPhysicalConnectionEstablished()`

### `onPhysicalConnectionLost()`

### `DeviceConnection(this.device, this.transport)`

### `_mapTransportStateToDeviceState(DeviceTransportState transportState)`

### `disconnect()`

### `unpair()`

### `ping()`

### `read()`

### `write()`

### `isConnected()`

### `retrieveBatteryLevel()`

### `getBleButtonState()`

### `getAudioCodec()`

### `performGetAudioCodec()`

### `playFindDevicePattern()`

Plays a distinctive three-pulse pattern so a nearby Omi can be located.

Haptic level 3 maps to a 500 ms vibration in the pendant firmware. The
gap leaves enough silence between writes for each pulse to be distinct.

### `performPlayToSpeakerHaptic(int mode)`

### `getStorageFileStats()`

### `performGetStorageFileStats()`

### `listStorageFiles()`

### `performListStorageFiles()`

### `deleteStorageFile(int fileIndex)`

### `performDeleteStorageFile(int fileIndex)`

### `stopStorageSync()`

### `performStopStorageSync()`

### `getRingStatus()`

### `performGetRingStatus()`

### `getRingInfo()`

### `performGetRingInfo()`

### `advanceRing(int newReadSeq)`

Send CMD_RING_ADVANCE — durably commits consumer progress.
Only call this AFTER the corresponding chunk has been safely persisted on the phone.

### `performAdvanceRing(int newReadSeq)`

### `enableRingCustody(int requestedCaps)`

### `performEnableRingCustody(int requestedCaps)`

### `clearRing()`

### `performClearRing()`

### `probeOfflineStorageCapability()`

A readable status confirms support. Only known transport capabilities or
completed GATT discovery can prove that this connection lacks storage.

### `getStorageList()`

### `performGetStorageList()`

### `performWriteToStorage(int numFile, int command, int offset)`

### `writeToStorage(int numFile, int command, int offset)`

### `cameraStartPhotoController()`

### `cameraStopPhotoController()`

### `hasPhotoStreamingCharacteristic()`

### `getFeatures()`

### `setLedDimRatio(int ratio)`

### `getLedDimRatio()`

### `setMicGain(int gain)`

### `getMicGain()`

### `onNetworkSocketReconnected()`

Called when the server transcription WebSocket reconnects after a
network-only outage (BLE stayed connected throughout). Override to
re-initialize device streaming if the device may have stopped sending
audio while the socket was dead.
