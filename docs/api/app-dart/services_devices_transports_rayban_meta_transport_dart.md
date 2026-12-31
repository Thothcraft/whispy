# `rayban_meta_transport.dart`

<small>`services/devices/transports/rayban_meta_transport.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/devices/transports/rayban_meta_transport.dart)</small>

## class `RayBanMetaTransport extends DeviceTransport`

Transport for Ray-Ban Meta glasses.

Camera/photo events come from the Meta Wearables Device Access Toolkit
through the native bridge; microphone audio comes from the platform
Bluetooth HFP route (the toolkit has no mic API). Both are exposed through
the same synthetic characteristic-stream vocabulary the rest of the device
layer speaks, mirroring WatchTransport.

### `framePhotoEvent(Uint8List jpegBytes, int orientationDegrees)`

Photo events cross the characteristic-stream seam as plain bytes: one
orientation byte (degrees / 90 → 0..3, matching ImageOrientation values)
followed by the JPEG payload.

### `_updateState(DeviceTransportState newState)`

### `_ensureBridgeSetup()`

### `connect()`

### `disconnect()`

### `isConnected()`

### `ping()`

### `getCharacteristicStream(String serviceUuid, String characteristicUuid)`

### `_getAudioStream()`

### `_getPhotoStream()`

### `readCharacteristic(String serviceUuid, String characteristicUuid)`

### `writeCharacteristic(String serviceUuid, String characteristicUuid, List<int> data)`

### `getAvailabilityMode()`

### `startAudioCapture()`

### `stopAudioCapture()`

### `startCamera()`

### `stopCamera()`

### `capturePhoto()`

### `getCameraPermissionStatus()`

### `requestCameraPermission()`

### `isGlassesAudioRouteActive()`

### `dispose()`
