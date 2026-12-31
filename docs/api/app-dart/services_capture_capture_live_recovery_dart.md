# `capture_live_recovery.dart`

<small>`services/capture/capture_live_recovery.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/capture_live_recovery.dart)</small>

## class `_LiveRecoveryState`

Mutable state for [_CaptureLiveRecovery]. Lives in one controller field so
the self-healing paths stay out of the controller body.

## extension `_CaptureLiveRecovery on CaptureController`

Live-capture recovery: reconnect the transcription socket after a server
close, a network change or an app resume, and never drop pendant audio that
arrives while capture holds no BLE listener.

### `_installLiveRecovery()`

### `_rememberingCodec(String deviceId, Future<BleAudioCodec> Function() read)`

### `_kickLiveRecoveryAfterClose(int? closeCode)`

### `_kickLiveRecovery(String reason)`

Bring capture back whenever it should be on: re-install a missing pendant
audio stream, and reconnect a socket that is not delivering transcripts.

### `_runKickedReconnect(CaptureSessionToken? token)`

One immediate keep-alive tick, under the same guards and in-flight
de-duplication as the periodic one.

### `_onOrphanAudio(String deviceId, List<int> packet)`

Pendant audio the transport received while capture held no listener.
Persist it to the safety WAL (later uploaded like any recording), then
try to bring live capture back.

The write is synchronous and never moves a WAL session boundary: frames
are stored only while the WAL already tracks this pendant's codec (the
pendant was the last source). Otherwise they are counted and dropped, so
orphan audio can never race a live start or retag a phone session.

### `_restartFromOrphanAudio(DateTime now)`

A pendant that streams to nobody: re-install the stream if capture still
owns it, or start capture if a connect skipped it (e.g. during a sync).

### `_recoverCaptureOnResume()`

Foreground: reconnect what is down, and start a connected pendant that
capture left idle (a skipped or failed start).

### `unawaited(streamDeviceRecording(device: _recordingDevice).catchError((Object error)`

### `_runDeferredDeviceStart()`

### `_commitMutedStartAsPaused()`

A mute that outlived the app process: the audio start correctly refused
to subscribe, so it never reached its own pause mark. Commit the session
as paused instead of failing it closed to idle, which hid Resume, dropped
the button subscription and left double-press nothing to resume.

### `_resumeStartingIdlePendant(CaptureEvent event)`

Resume (app, quick action or pendant double-press). Muted with no paused
session, Resume only clears the mute, so also start the idle pendant.

## Functions

### `_emitCaptureRecovery(CaptureRecoveryObservedKind kind, CaptureRecoveryObservedTrigger trigger)`

Capture-recovery analytics; one registered event, bounded fields.
