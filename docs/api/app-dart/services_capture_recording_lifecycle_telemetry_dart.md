# `recording_lifecycle_telemetry.dart`

<small>`services/capture/recording_lifecycle_telemetry.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/recording_lifecycle_telemetry.dart)</small>

## class `RecordingLifecycleTelemetry`

Owns the analytics identity and timing for one mobile capture session.

[RecordingLifecycleTelemetry.requestedEvent] is capture-session preparation.
It is minted before audio exists, including when a session rolls, so it is
not by itself the user-attempt funnel. `request_origin` records only proven
caller intent:
- `explicit_user` for a user start (`PhoneStartRequested`) or an explicit
Transcribe Later start (`PhoneBatchStartRequested(auto: false)`).
- `automatic_roll` when a batch-mode change rolls an in-progress phone session.
- `unknown` for device connect, handoff resume, offline fallback, and every
path that does not prove intent. Do not invent user intent.

Preparing a session mints the ID early enough to send it to `/v4/listen`,
but does not claim that recording started until the capture source confirms
it is producing audio.

### `observeAudio(int bytes)`

Counts capture observations, never inferred loss or server persistence.

### `observeSent(int bytes)`

### `observeTranscript()`

### `observeSocketError()`

### `observeConnected()`

### `completionFacts()`

Facts for the live session, or the session that most recently completed.

### `_emitProductionEvent(String eventName, Map<String, dynamic> properties)`

### `_requestOrigin(String origin) => switch (origin)`

### `observeCustomLiveAudioEligibility()`

### `_durationSeconds(DateTime startedAt)`

### `_wholeSeconds(DateTime startedAt)`

### `_emit(String eventName, Map<String, dynamic> properties)`

### `_clear()`

### `_normalizeReason(String reason) => switch (reason)`

### `_normalizeFailureClass(String failureClass) => switch (failureClass)`
