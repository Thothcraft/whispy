# `rayban_meta_connection.dart`

<small>`services/devices/connectors/rayban_meta_connection.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/devices/connectors/rayban_meta_connection.dart)</small>

## class `RayBanMetaDeviceConnection extends DeviceConnection`

Ray-Ban Meta glasses as an Omi capture device.

Adapter over [RayBanMetaTransport]: audio arrives as PCM16 mono frames from
the glasses' Bluetooth HFP microphone, photos as JPEG bytes from the Meta
Wearables Device Access Toolkit camera. In the labeled audio-only fallback
(toolkit not in this build) every camera capability honestly reports
unavailable — no faked success.

### `isConnected()`

### `disconnect()`

### `performRetrieveBatteryLevel()`

### `performGetAudioCodec()`

### `getCameraPermissionStatus()`

### `requestCameraPermission()`

### `capturePhoto()`

Captures a single photo on demand; it arrives through the image listener.

### `performCameraStartPhotoController()`

### `performCameraStopPhotoController()`

### `performHasPhotoStreamingCharacteristic()`

### `performGetButtonState()`

### `performPlayToSpeakerHaptic(int mode)`

### `performGetStorageList()`

### `performWriteToStorage(int numFile, int command, int offset)`

### `performGetFeatures()`

### `performSetLedDimRatio(int ratio)`

### `performGetLedDimRatio()`

### `performSetMicGain(int gain)`

### `performGetMicGain()`
