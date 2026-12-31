# `AppState+Transcription.swift`

<small>`AppState/AppState+Transcription.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/AppState/AppState+Transcription.swift)</small>

## extension `AppState`

### `toggleTranscription()`

### `startMicCaptureIfNeeded()`

### `startSystemAudioCaptureIfNeeded()`

### `reconcileCapture()`

Bring microphone + system-audio capture into line with the current System Audio mode and
meeting state. Idempotent and safe to call repeatedly — invoked on capture start, when the
System Audio mode setting changes, and when the meeting detector flips.

In "Only during meetings" mode the *entire* recording is gated: with no active call neither the
microphone nor system audio is captured (the mic indicator stays dark). When a call is
detected, both start; when it ends, both pause. In Always/Never the microphone runs for the
whole session and system audio follows the mode. Overlapping async start/stop is serialized
via `captureGateInFlight` / `captureReconcilePending`.

### `surfaceMicrophonePermissionAlert()`

### `startBleAudioCapture()`

Start BLE device audio capture

### `startButtonEventListener()`

Start listening for button events from BLE device

### `handleButtonEvent(_ buttonState: [UInt8])`

Handle button events from BLE device

### `stopButtonEventListener()`

Stop button event listener

### `handleLocalSTTModelLoadFailure()`

### `handleCloudSTTReconnectFailure()`

### `stopAudioCapture()`

Stop audio capture services (but keep transcript data for saving)

### `trimTranscriptStateForMemoryPressure()`

Aggressively trim transcript state to free memory (called by ResourceMonitor during critical memory pressure).
Segments are already persisted in SQLite, so trimming in-memory state is safe.

### `automationStartCaptureTestSession()`

Start a headless capture session without mic/audio — T2 hermetic only.

### `automationInjectCaptureTestTranscript(text: String)`

### `automationInjectCaptureTestTranscriptMulti(segmentsJSON: String)`

Hermetic multi-speaker inject: accepts a JSON array of segment objects
`[{"text":"...","speaker":"SPEAKER_00","speaker_id":0,"is_user":true}, ...]`.

### `automationStopCaptureTestSession()`

Hermetic capture teardown: mirrors the session-finalization portion of
`stopTranscription()` (finish session, finalize conversation, clear live
transcript state, reload conversations) without stopping the audio engine
or cloud STT WebSocket. Keep this in sync when `stopTranscription()` changes.
