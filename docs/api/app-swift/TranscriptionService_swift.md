# `TranscriptionService.swift`

<small>`TranscriptionService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/TranscriptionService.swift)</small>

## class `TranscriptionService : @unchecked Sendable`

Service for real-time speech-to-text transcription.
Conversation capture: Python backend `/v4/listen` WebSocket (speech profiles, speaker assignment, memory events).
PTT live streaming: Python backend `/v2/voice-message/transcribe-stream` WebSocket (transcription only).
PTT batch: Python backend `/v2/voice-message/transcribe` REST API.
Full stereo batch: removed (formerly Rust proxy Deepgram, now dead code).

### `finishStream()`

Flush remaining audio and (for PTT mode) tell the backend to finalize transcription.
PTT live mode calls this to get the final transcript segment before closing.
In PTT mode, sends a "finalize" text message so the backend flushes any sub-threshold
audio to Deepgram and triggers its endpointing/finalization.
In conversation mode, just flushes the local audio buffer (no "finalize" — `/v4/listen`
manages its own endpointing via the pusher pipeline).

### `stop(discardBufferedAudio: Bool = false)`

Stop the transcription service

### `markFinalizationReason(_ reason: String)`

Tell the live listen session why this recording is being closed before the
socket is cancelled. The backend stamps this provenance onto the current
conversation before durable finalization, so internal max-duration
rotations cannot produce a notes-ready receipt.

### `notifySpeakerAssigned(personId: String, segmentIds: [String])`

### `sendAudio(_ data: Data)`

Send audio data to the backend (buffered for efficiency)

### `handleDisconnection()`

### `cleanupAndReconnect()`

Cleanup a failed/pending connection and schedule reconnect.
Unlike handleDisconnection(), this works even when isConnected is false (pre-handshake failures).

### `parseBackendResponse(_ text: String)`

Parse response from Python backend transcription WebSocket.
Message types:
1. JSON array = transcript segments (primary, from `/v2/voice-message/transcribe-stream`)
2. JSON object with "type" field = message event (from `/v4/listen` only, kept for compatibility)
3. Plain text "ping" = heartbeat (ignore)
Visible to tests (`@testable import`) so ListenProtocolTests can drive real callback dispatch.

## enum `StreamingMode`

Streaming mode determines which backend endpoint and parameters are used.

## struct `BackendTranslation : Decodable`

Translation from backend (lang code + translated text)

## struct `BatchTranscriptionResult : Equatable`

The backend-selected provider for one pre-recorded PTT request.

## struct `BackendSegment : Decodable`

Transcript segment from Python backend
Matches `models.transcript_segment.TranscriptSegment` on the backend

## struct `ListenEvent`

Message event (from `/v4/listen` only — not used by PTT transcribe-stream)
JSON object with a `type` field indicating the event kind

## enum `TranscriptionError : LocalizedError`

## class `WebSocketConnectionDelegate : NSObject, URLSessionWebSocketDelegate, @unchecked Sendable`

## enum `WebSocketConnectionAttempt`

## extension `TranscriptionService`
