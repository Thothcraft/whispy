# `pure_polling.dart`

<small>`services/sockets/pure_polling.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/sockets/pure_polling.dart)</small>

## enum `PurePollingStatus`

## class `AudioPollingConfig`

## class `ISttProvider`

## class `PurePollingSocket implements IPureSocket`

### `setListener(IPureSocketListener listener)`

### `connect()`

### `_startBufferFlushTimer()`

### `setAudioOffset(double offsetSeconds)`

### `_flushBuffer()`

### `_requeueFrames(List<Uint8List> frames)`

Puts frames that failed to transcribe back at the front of the buffer
(ahead of anything captured since the attempt started), trimming the
oldest audio if the combined buffer now exceeds [AudioPollingConfig.maxBufferBytes].

### `disconnect()`

### `stop()`

### `onClosed([int? closeCode])`

### `onError(Object err, StackTrace trace)`

### `onMessage(dynamic message)`

### `onConnected()`

### `send(dynamic message)`

### `retryLocalTranscription()`

### `flushNow()`
