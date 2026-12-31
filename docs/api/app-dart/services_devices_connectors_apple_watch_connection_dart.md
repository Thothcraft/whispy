# `apple_watch_connection.dart`

<small>`services/devices/connectors/apple_watch_connection.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/devices/connectors/apple_watch_connection.dart)</small>

## class `AppleWatchDeviceConnection extends DeviceConnection`

### `checkPermissionAndStartRecording()`

Returns true if recording started, false if permission is needed

### `requestPermissionAndStartRecording()`

Request microphone permission and handle app relaunch

### `checkAndStartRecordingOnRelaunch()`

### `_setWaitingForPermissionFlag(bool waiting)`

### `_getWaitingForPermissionFlag()`

### `isConnected()`

### `disconnect()`

### `performRetrieveBatteryLevel()`

### `getDeviceInfo()`

### `performGetButtonState()`

### `performGetAudioCodec()`

### `performPlayToSpeakerHaptic(int mode)`

### `performGetStorageList()`

### `performWriteToStorage(int numFile, int command, int offset)`

### `cameraStartPhotoController()`

### `cameraStopPhotoController()`

### `performHasPhotoStreamingCharacteristic()`

### `performGetFeatures()`

### `performSetLedDimRatio(int ratio)`

### `performGetLedDimRatio()`

### `performSetMicGain(int gain)`

### `performGetMicGain()`

### `performCameraStartPhotoController()`

### `performCameraStopPhotoController()`
