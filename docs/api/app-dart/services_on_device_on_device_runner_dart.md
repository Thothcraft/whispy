# `on_device_runner.dart`

<small>`services/on_device/on_device_runner.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/on_device/on_device_runner.dart)</small>

## class `PreparedContinuationDisabled implements Exception`

## class `OnDeviceRunner with WidgetsBindingObserver`

Owns only finalized phone-only WALs. The WAL generation fences every asynchronous publish.

### `start()`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `_process(Wal wal, int generation)`

### `deleteLocal(String id)`

### `cancel()`

### `dispose()`

## Functions

### `readOnDeviceChunks(File file, int framesPerSecond)`

Read only complete frames. Malformed custody is an error, never a partial success.
