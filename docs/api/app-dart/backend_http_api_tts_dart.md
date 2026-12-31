# `tts.dart`

<small>`backend/http/api/tts.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/tts.dart)</small>

## class `TtsUnavailableException implements Exception`

Raised when the TTS endpoint is temporarily unavailable (503), the user is
rate-limited (429), or the request failed before audio arrived (status 0).

## class `TtsAudioStream`

A response body that can be consumed while the TTS server is still writing
it. [contentLength] is absent for chunked responses.

## class `TtsSynthesisRequest`

Starts immediately and remains cancellable both before response headers and
while the response body is streaming.

## Functions

### `cancel()`

### `send()`
