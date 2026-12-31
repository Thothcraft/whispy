# `connection_wait.dart`

<small>`services/integrations/connection_wait.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/integrations/connection_wait.dart)</small>

## enum `ConnectionProbe`

## enum `ConnectionWaitOutcome`

## class `ConnectionWait`

One authorization attempt owns one bounded, non-overlapping probe loop.
Persistent connection state remains in the provider/page that supplies [probe].

### `start()`

### `refresh()`

Foreground return requests a fresh probe without overlapping a slow read.

### `_finish(ConnectionWaitOutcome outcome)`

### `_check()`
