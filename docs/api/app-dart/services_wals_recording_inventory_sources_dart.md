# `recording_inventory_sources.dart`

<small>`services/wals/recording_inventory_sources.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/recording_inventory_sources.dart)</small>

## class `RecordingInventoryPreferences`

### `capture(Set<String> names, Object? Function(String) read)`

### `fileReferenceNames()`

Conservative alias fence. Build once off UI, never scan a pending-file
archive for each unlink on the capture queue. Names stay device-local.

### `matches(RecordingInventoryPreferences other)`

## Functions

### `_decode(Uint8List bytes, String kind)`

### `invalid(Object? row)`

### `_validWalReferenceRow(Object? value)`

### `_kind(String name)`

### `_decodeRingReferences(Object? decoded)`

### `fields(Map value, Set<String> allowed)`
