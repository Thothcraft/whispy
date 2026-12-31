# `sync_transfer_keep_alive.dart`

<small>`services/wals/sync_transfer_keep_alive.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/sync_transfer_keep_alive.dart)</small>

## class `SyncTransferKeepAlive`

Mobile refcount around bounded native recording-transfer execution.

Acquiring the first ref starts [SyncTransferForegroundService] (dataSync FGS
+ PARTIAL_WAKE_LOCK) on Android so BLE/cloud WAL drains survive screen-off
(#5221). On iOS it owns a finite UIApplication background task. The last
release, [releaseAll], or engine teardown stops the native lease.

### `_handleNativeCall(MethodCall call)`

### `acquire()`

### `release()`

### `releaseAll()`

Drop every ref and stop the native service. Used by cancel and dispose so
the notification cannot outlive the transfer the user just stopped.

### `_invokeStart()`

### `_invokeStop()`
