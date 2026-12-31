# `apple_watch_bridge.dart`

<small>`services/bridges/apple_watch_bridge.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/bridges/apple_watch_bridge.dart)</small>

## class `AppleWatchFlutterBridge implements WatchRecorderFlutterAPI`

Public bridge that implements Pigeon callbacks and forwards them to Dart-side listeners.

### `onAudioData(Uint8List audioData)`

### `onAudioChunk(Uint8List audioChunk, int chunkIndex, bool isLast, double sampleRate)`

### `onRecordingStarted()`

### `onRecordingStopped()`

### `onRecordingError(String error)`

### `onMicrophonePermissionResult(bool granted)`

### `onMainAppMicrophonePermissionResult(bool granted)`

### `onWatchBatteryUpdate(double batteryLevel, int batteryState)`
