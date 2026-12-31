# `rayban_meta_bridge.dart`

<small>`services/bridges/rayban_meta_bridge.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/bridges/rayban_meta_bridge.dart)</small>

## class `RayBanMetaFlutterBridge implements RayBanMetaFlutterAPI`

Public bridge that implements Pigeon callbacks and forwards them to Dart-side listeners.

### `onRegistrationStateChanged(String state)`

### `onGlassesDiscovered(RayBanMetaGlasses glasses)`

### `onConnectionStateChanged(String deviceId, String state)`

### `onAudioFrame(Uint8List pcm16Frame, double sampleRate)`

### `onAudioRouteChanged(bool glassesRouteActive)`

### `onPhotoCaptured(Uint8List jpegBytes, int orientationDegrees)`

### `onCameraStateChanged(String state)`

### `onCameraPermissionChanged(String status)`

### `onError(String code, String message)`
