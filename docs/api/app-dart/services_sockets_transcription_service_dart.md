# `transcription_service.dart`

<small>`services/sockets/transcription_service.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/sockets/transcription_service.dart)</small>

## class `SpeechProfileTranscriptSegmentSocketService extends TranscriptSegmentSocketService`

## class `ConversationTranscriptSegmentSocketService extends TranscriptSegmentSocketService`

## class `CustomSttTranscriptSegmentSocketService extends TranscriptSegmentSocketService`

## enum `SocketServiceState`

## class `TranscriptSegmentSocketService implements IPureSocketListener`

### `hasCurrentListenOwner(String uid)`

### `_captureListenOwner(String uid)`

### `subscribe(Object context, ITransctiptSegmentSocketServiceListener listener)`

### `unsubscribe(Object context)`

### `start()`

### `send(dynamic message)`

### `sendEvidenceFrame(WalFrame frame)`

S1 optional source unit. WebSocket ordering binds this control record to
exactly the next binary frame; the server verifies its byte digest.

### `_sendUserStopReason()`

Best-effort: a failed send never blocks the close.

### `sendText(String message)`

### `requestFirstOnboardingQuestion()`

### `_sendClientState()`

### `_attachClientState()`

### `_detachClientState()`

### `onClosed([int? closeCode])`

### `onError(Object err, StackTrace trace)`

### `onMessage(event)`

### `_dropSecretSegments(List<dynamic> segments)`

### `onConnected()`

## class `TranscriptSocketServiceFactory`

### `isCodecSupportedForCustomStt(BleAudioCodec codec)`

Check if a codec is supported for custom STT

### `includeSpeechProfileForCustomSecondary(String? sttConfigId)`

S19: synthesized freemium local mode is unnamed. User Custom STT keeps
today's speech-profile request on the Omi secondary socket.

### `_createStreamingSocket(int sampleRate, BleAudioCodec codec, CustomSttConfig config)`

Create streaming WebSocket for live STT

### `_createPollingSocket(int sampleRate, BleAudioCodec codec, CustomSttConfig config)`

Create polling HTTP socket for batch STT

### `_buildUrlWithParams(String baseUrl, Map<String, String> params)`

Build URL with query parameters
