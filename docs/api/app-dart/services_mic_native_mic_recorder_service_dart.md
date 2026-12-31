# `native_mic_recorder_service.dart`

<small>`services/mic/native_mic_recorder_service.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/mic/native_mic_recorder_service.dart)</small>

## class `NativeMicRecorderService implements IMicRecorderService, PhoneMicFlutterApi`

iOS/Android [IMicRecorderService] backed by the native PhoneMic module — an
AVAudioEngine capture layer with self-healing interruption and route-change
recovery.

Interruptions are NOT restarted from Dart: the native controller resumes
itself and this service only mirrors state into the existing callbacks
(`onInterruption(true/false)` for UI state, `onRecording` on resume). The
3s stall watchdog — same constants as [MicRecorderService] — stays as the
outer safety net: CaptureController escalates a stall to stop()+start().

Session identity: each start()/startBatch() mints a new monotonically
increasing [_sessionId] and passes it to native. Every FlutterApi event
carries the id of the session it belongs to, and every handler drops events
whose id is not the current one — so a stale terminal `idle` from a
just-stopped session cannot clobber a fresh session, and a de-synced restart
converges: native adopts the new id on a start onto a still-live session and
re-emits its current state under it, so `running` reaches the new session even
without a fresh `starting`. stop() always forwards to native (killing any
orphaned session) and only runs local teardown once.

### `stop()`

### `onAudioFrame(Uint8List pcm16leMono16k, int sessionId)`

### `onStateChanged(PhoneMicCaptureState state, int sessionId)`

### `onCaptureError(String code, String message, int sessionId)`

### `onBatchProgress(double capturedSeconds, int sessionId)`

### `_startStallWatchdog()`

### `_onPacedStallTick()`

### `_cancelStallWatchdog()`

### `_startBatchWatchdog()`

### `_onPacedBatchTick()`

### `_cancelBatchWatchdog()`

### `probeStallAfterForeground()`

### `_clearCallbacks()`
