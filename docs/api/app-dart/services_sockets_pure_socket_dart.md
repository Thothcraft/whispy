# `pure_socket.dart`

<small>`services/sockets/pure_socket.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/sockets/pure_socket.dart)</small>

## enum `PureSocketStatus`

## class `IPureSocketListener`

## class `IPureSocket`

## class `PureSocketMessage`

## class `PureSocket implements IPureSocket`

### `setListener(IPureSocketListener listener)`

### `connect()`

### `_retireChannel()`

### `disconnect()`

### `stop()`

### `onClosed([int? closeCode])`

### `_getCloseCodeReason(int? code)`

### `onError(Object err, StackTrace trace)`

### `onMessage(dynamic message)`

### `onConnected()`

### `send(message)`
