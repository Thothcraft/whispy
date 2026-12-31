# `omi_connection.dart`

<small>`services/devices/connectors/omi_connection.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/devices/connectors/omi_connection.dart)</small>

## class `OmiDeviceConnection extends DeviceConnection`

### `_audioResubscribeGate()`

### `onPhysicalConnectionEstablished()`

### `unawaited(()`

### `onPhysicalConnectionLost()`

### `_endCustodySession()`

### `_probeRingCustody()`

### `_runRingCustodyProbe()`

### `_runRingCustodyProbeInner()`

### `_enableLiveCustody()`

### `_enableAfterProbe()`

### `_runEnableAfterProbe(int epoch, Object token)`

### `retryRingCustodyProbe()`

### `_noteInfoDropped(RingInfo info)`

### `_emitCustodyTelemetry(String action, RingInfo info)`

### `performSyncTime()`

### `performRetrieveBatteryLevel()`

### `performGetButtonState()`

### `performGetAudioCodec()`

### `getStorageList()`

### `performGetStorageList()`

### `performGetStorageFileStats()`

### `performListStorageFiles()`

### `performDeleteStorageFile(int fileIndex)`

### `performStopStorageSync()`

### `performGetRingStatus()`

### `performGetRingInfo()`

### `_getRingInfoLocked()`

### `performAdvanceRing(int newReadSeq)`

### `performEnableRingCustody(int requestedCaps)`

### `_enqueueStorageCommand(()`

### `_clearRingLocked()`

### `performPlayToSpeakerHaptic(int level)`

### `performWriteToStorage(int numFile, int command, int offset)`

### `performCameraStartPhotoController()`

### `performCameraStopPhotoController()`

### `performCameraTakePhoto()`

### `performHasPhotoStreamingCharacteristic()`

### `renameDevice(String name)`

thothcraft: persist a new BLE advert name on the pendant (the
firmware's settings-name char stores it in NV — the next advert
carries it, so scans find "thoth" devices).

### `performSetLedDimRatio(int ratio)`

### `performGetLedDimRatio()`

### `performGetFeatures()`

### `performSetMicGain(int gain)`

### `performGetMicGain()`

### `setCaptureMuted(bool muted)`

Write the persistent capture mute flag. Old firmware without the
characteristic / feature bit is a no-op (caller keeps the local pref).

### `_featuresCharacteristicAbsent()`

Only a discovered GATT table proves legacy firmware; before discovery
the native transport reports every characteristic as missing.

### `getCaptureMuted()`

Read the pendant mute flag. Returns null when the characteristic is
missing (legacy firmware) so the app can fall back to local prefs.

### `readChargingStatus()`

Null means the charging state is unknown; it must not create a charge edge.

### `parseSerialNumber(List<int> value)`

### `getDeviceInfo()`

Get device information from Omi device

## class `_CountedSubscription <T> implements StreamSubscription<T>`

### `_release()`

### `cancel()`

### `onDone(void Function()? handleDone) => _inner.onDone(()`
