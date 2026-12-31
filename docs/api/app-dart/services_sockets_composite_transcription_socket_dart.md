# `composite_transcription_socket.dart`

<small>`services/sockets/composite_transcription_socket.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/sockets/composite_transcription_socket.dart)</small>

## class `CompositeTranscriptionSocket implements IPureSocket`

### `setListener(IPureSocketListener listener)`

### `connect()`

### `_disconnectBothQuietly()`

Disconnect both sockets without triggering composite callbacks

### `_clearPendingSuggestedTranscripts()`

### `_continueWithPrimary(String reason)`

### `disconnect()`

### `stop()`

### `_enterDegraded(String reason)`

### `_clearDegraded()`

### `_scheduleSecondaryRetry()`

### `_retrySecondary()`

### `_onSocketClosed(String name, int? closeCode)`

Called when either socket closes unexpectedly

### `_onSocketError(String name, Object err, StackTrace trace)`

Called when either socket errors

### `send(dynamic message)`

### `sendEvidenceAudioFrame(String evidence, List<int> audio)`

Source evidence describes the next binary frame on the Omi connection.
Keep the pair together and honor the same raw-audio consent as [send].

### `_onPrimaryMessage(dynamic message)`

### `_forwardAsSuggestedTranscript(dynamic message)`

### `_queueSuggestedTranscript(String message)`

### `_flushPendingSuggestedTranscripts()`

### `_onSecondaryMessage(dynamic message)`

### `onConnected()`

### `onMessage(dynamic message)`

### `onClosed([int? closeCode])`

### `onError(Object err, StackTrace trace)`

## class `_PrimarySocketListener implements IPureSocketListener`

## class `_SecondarySocketListener implements IPureSocketListener`
