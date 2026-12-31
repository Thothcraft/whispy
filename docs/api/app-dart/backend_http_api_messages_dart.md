# `messages.dart`

<small>`backend/http/api/messages.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/messages.dart)</small>

## class `ChatPageContext`

Hard-scope payload for POST /v2/messages `context` (#4515).

## class `VoiceTranscriptionException implements Exception`

A voice-message transcription failure with the server's HTTP status, so the caller can
log what failed and tell a server fault from a bad clip. The body is not read: the status
carries the distinction, and response bodies decode only through generated models.

## Functions

### `parseMessageHistory(String body)`

### `parseMessageChunk(String line, String messageId)`

### `parseVoiceMessageStreamChunk(String line, String messageId)`

Decodes voice-message-specific terminal SSE errors.

The voice endpoint emits typed transcription failures as
`error: {"message":"..."}` while quota failures keep their legacy
`error:402:<body>` shape. Never surface a malformed server frame directly:
return the established generic error chunk instead.

### `unawaited(cancelSignal.then((_)`

### `getInitialAppMessage(String? appId)`

### `_filesUrl(String path, String? appId)`

### `_keepPosterFrame(List<File> frames, String fileId)`

Copies the clip's first sampled frame out of the sampler's temp directory, which
[SampledChatVideo.dispose] deletes, so the sent bubble can show it as the preview.

### `reportMessageServer(String messageId)`
