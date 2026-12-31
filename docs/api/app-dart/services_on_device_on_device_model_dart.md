# `on_device_model.dart`

<small>`services/on_device/on_device_model.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/on_device/on_device_model.dart)</small>

## enum `OnDeviceModelPhase`

## class `OnDeviceModelStatus`

## class `OnDeviceModel extends ChangeNotifier`

The speech model on-device transcription runs on: whether it is here, and getting or removing
it. UI reads [status] and listens; it never touches files.

## class `UnavailableOnDeviceModel extends OnDeviceModel`

A model this phone does not have and cannot get yet.

### `refresh()`

### `cancel()`

### `remove()`

## class `WhisperOnDeviceModel extends OnDeviceModel`

The Android Whisper model, in the directory [FreemiumTranscriptionService] already reads
(`<app support>/models/ggml-<name>.bin`), from the same source the Transcription settings page
downloads it from.

### `_set(OnDeviceModelStatus status)`

### `refresh()`

### `cancel()`

### `remove()`

## class `AppleOnDeviceModel extends OnDeviceModel`

Apple assets are OS-managed; Parakeet v2 is an explicit Wi-Fi-aware setup download.

### `_markDetectionUnavailable()`

### `_applyStatus(Map<String, dynamic>? value)`

### `refresh()`

### `remove()`

### `dispose()`
