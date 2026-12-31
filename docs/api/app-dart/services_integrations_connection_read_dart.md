# `connection_read.dart`

<small>`services/integrations/connection_read.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/integrations/connection_read.dart)</small>

## class `ConnectionReadCancelled implements Exception`

## class `ConnectionRead <T>`

A caller-owned deadline that can release even a non-cooperative dependency.
The underlying SDK/HTTP operation may finish later; it cannot publish twice.

### `_complete(T value)`

### `_fail(Object error, [StackTrace? stack])`
