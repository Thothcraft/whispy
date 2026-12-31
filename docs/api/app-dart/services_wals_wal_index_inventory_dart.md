# `wal_index_inventory.dart`

<small>`services/wals/wal_index_inventory.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/wal_index_inventory.dart)</small>

## class `WalIndexInventory`

Tracks all custody buckets together. Moving a row between buckets is not a
deletion. Only changed identities are visited when taking a disk delta.

### `primeLoaded(Iterable<Wal> loaded)`

### `_changed(Wal wal)`

### `add(Wal wal)`

### `remove(Wal wal)`

### `takeDelta()`

Serialization happens synchronously at admission, before any await. The
worker never receives a mutable Wal (or its listener graph/full inventory).

### `retry(WalIndexDelta delta)`

## class `WalIndexDelta`

## class `WalTrackedList extends ListBase<Wal>`

### `_register(Wal wal)`

### `_unregister(Wal wal)`

### `length(int value)`

### `add(Wal element)`

### `addAll(Iterable<Wal> iterable)`

### `insert(int index, Wal element)`

### `removeAt(int index)`

### `remove(Object? element)`

### `removeWhere(bool Function(Wal) test)`
