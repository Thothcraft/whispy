# `watch_link.dart`

<small>`thoth/watch_link.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/thoth/watch_link.dart)</small>

## class `WatchImuLink`

### `applyStyle(int face, String hex, int apps)`

### `showThoth(String text)`

Explicitly selected finding via PineTime's existing Alert Notification Service.

### `connect(String uuid)`

Connect + subscribe motion notifications on [uuid].

### `_subscribeMotion(String uuid)`

Subscribe motion notifications — the thoth-fork stamped stream
carries tick+seq; fall back to the stock RawMotion char.

### `_subscribeMotionWithRetry(String uuid)`

Service discovery can lag device-ready by a beat on reconnect — retry
briefly before declaring the link dead.

### `_armStallWatchdog()`

### `_checkStall()`

### `disconnect()`

### `unlink()`

User-initiated unlink — drops the saved pairing and stops native
auto-reconnect. [disconnect] alone keeps the watch armed.

### `_onRaw(Uint8List v)`

### `_onStamped(Uint8List v)`

### `_add(double x, double y, double z)`

### `_flush()`

### `_postEvidence(Map<String, dynamic> obs)`
