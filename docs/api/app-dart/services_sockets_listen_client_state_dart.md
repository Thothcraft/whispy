# `listen_client_state.dart`

<small>`services/sockets/listen_client_state.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/sockets/listen_client_state.dart)</small>

## class `ListenClientStateSnapshot`

## class `ListenClientState extends ValueNotifier<ListenClientStateSnapshot>`

### `super(ListenClientStateSnapshot(foreground: _initiallyForeground(), transcriptVisible: false))`

### `_drainSurfaceReports()`

### `_postSurface(Map<String, Object> payload)`

### `dispose()`

### `startSurfaceReporting()`

### `_initiallyForeground()`

### `onLifecycle(AppLifecycleState state)`

`inactive` (e.g. the notification shade) still counts as in front.

### `capturePageOpened()`

### `capturePageClosed()`

### `_publish()`
