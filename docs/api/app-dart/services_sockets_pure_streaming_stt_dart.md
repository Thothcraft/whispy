# `pure_streaming_stt.dart`

<small>`services/sockets/pure_streaming_stt.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/sockets/pure_streaming_stt.dart)</small>

## class `StreamingSttConfig`

Configuration for streaming STT WebSocket connections

## class `SttSegmentBounds`

Bounds of one transcription delta on the audio timeline, in seconds.

## class `SttAudioTimeline`

Timeline of the audio a streaming provider has actually been given.

Providers that stream incremental transcription deltas (Gemini Live's
`inputTranscription`) emit as many deltas as they like per utterance, so the
delta count says nothing about elapsed audio. Stamping deltas with a fixed
stride therefore drifts arbitrarily far ahead of the recording. Counting the
PCM actually sent keeps every delta anchored to the audio it came from.

### `addPcm(int byteLength)`

Account for PCM forwarded to the provider.

### `nextSegment()`

Bounds for the next delta: the audio consumed since the previous one.

A delta that arrives before any new audio (a correction of what was
already transcribed) collapses onto the previous end instead of inventing
time, so the timeline never runs ahead of the recording.

### `reset()`

Drop back to an empty timeline for a fresh session.

## class `GeminiStreamingSttSocket implements IPureSocket`

Gemini Live streaming socket with setup message and base64 audio encoding

### `setListener(IPureSocketListener listener)`

### `connect()`

### `_sendSetupMessage()`

### `_handleMessage(dynamic message)`

### `send(dynamic message)`

### `disconnect()`

### `stop()`

### `onConnected()`

### `onMessage(dynamic message)`

### `onClosed([int? closeCode])`

### `onError(Object err, StackTrace trace)`

## class `PureStreamingSttSocket implements IPureSocket`

Streaming STT socket that sends audio immediately and receives transcripts in real-time

### `setListener(IPureSocketListener listener)`

### `connect()`

### `_startKeepAlive()`

### `_handleMessage(dynamic message)`

### `send(dynamic message)`

### `sendCloseSignal()`

Send close signal to streaming provider (e.g., Deepgram's CloseStream)

### `disconnect()`

### `stop()`

### `onConnected()`

### `onMessage(dynamic message)`

### `onClosed([int? closeCode])`

### `onError(Object err, StackTrace trace)`
