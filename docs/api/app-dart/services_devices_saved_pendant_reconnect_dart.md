# `saved_pendant_reconnect.dart`

<small>`services/devices/saved_pendant_reconnect.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/devices/saved_pendant_reconnect.dart)</small>

## class `SavedPendantReconnect`

One saved target, one connection attempt, one capped timer. Flags never gate I/O.

### `_emit(String trigger, int attempt, String result, int elapsed)`

### `start()`

### `stop()`

### `_resetEpisode()`

### `refreshPolicy()`

### `_refreshPolicy()`

### `_syncTarget()`

### `_retireTargets()`

### `stateChanged(String id, bool isConnected)`

### `_schedule()`

### `ensure(String trigger)`

## Functions

### `recordSavedReconnect(String trigger, int attempt, String result, int disconnectedMs)`

Both platforms use this schema. Never send the peripheral identifier to analytics.
