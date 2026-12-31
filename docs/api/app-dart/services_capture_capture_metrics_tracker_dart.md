# `capture_metrics_tracker.dart`

<small>`services/capture/capture_metrics_tracker.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/capture_metrics_tracker.dart)</small>

## class `CaptureMetricsTracker`

### `addMetricsListener()`

### `removeMetricsListener()`

### `addBleBytes(int count)`

### `addSocketBytes(int count)`

### `start()`

### `calculate()`

### `calculateForTesting()`

### `stop()`

### `setAppActive(bool active)`

The 5-second sampler exists only to refresh the on-screen diagnostics UI.
Audio byte accounting remains monotonic while the app is backgrounded.

### `_syncTimer()`

### `dispose()`
