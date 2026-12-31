# `wal_index_worker.dart`

<small>`utils/wal_index_worker.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/wal_index_worker.dart)</small>

## class `WalIndexWorker`

Owns serialized index state and all whole-index work off the UI isolate.
Requests are serial; success is sent only after flush + atomic rename.

### `_fail(FileSystemException error)`

### `apply(Map<int, Map<String, dynamic>> changed, List<int> removed)`

### `_apply(Map<int, Map<String, dynamic>> changed, List<int> removed)`

## Functions

### `_runIndexWorker((String, String?, SendPort, SendPort?) args)`
