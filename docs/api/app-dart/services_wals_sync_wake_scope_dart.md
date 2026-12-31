# `sync_wake_scope.dart`

<small>`services/wals/sync_wake_scope.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/sync_wake_scope.dart)</small>

## class `SyncWakeScope`

Process-local admission fence for an OS-granted backlog pass. BLE links and
storage remain available, but no callback may start a live listen session.
