# `live_preview_controller.dart`

<small>`services/live_preview/live_preview_controller.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/live_preview/live_preview_controller.dart)</small>

## enum `LivePreviewPhase`

What the live transcript surface shows for an admitted local-preview session.

## class `LivePreviewLine`

## class `LivePreviewController extends ChangeNotifier`

Display-only on-device preview for mobile local-preview sessions.

It is deliberately a separate model from CaptureController.segments: preview
text never reaches LocalSegmentStore, the in-progress REST poll, the segment
arrival ledger used for WAL retention, or conversation creation. Audio is a
decoded COPY taken off the capture taps; the BLE/mic path only enqueues
into a bounded queue, and on overload preview audio is dropped, never capture
audio.

### `_startEngine(int generation)`

### `_onRuntimeFailure(int generation, Object error)`

The running engine died: close its run, then try the next engine once;
otherwise settle in the calm no-engine state. Lines already shown stay.

### `revoke()`

Admission ended (socket closed, server revoked, reconnecting). Lines are
kept so a quick re-admission within the same capture continues them.

### `endCapture()`

The capture ended (stop, account change, dispose): the record replaces the
preview through the conversation list's normal refresh, so drop it all.

### `_stopEngine()`

### `_resetSessionTelemetry()`

### `onPendantPacket(List<int> packet, BleAudioCodec codec)`

Pendant tap: a raw BLE packet including its three-byte transport header.
The packet is copied; capture's own bytes are never touched.

### `onPhonePcm(List<int> pcm)`

Phone-mic tap: PCM16 16 kHz mono.

### `_enqueue(_PreviewAudio audio)`

### `_scheduleDrain()`

Decode work runs on later event-loop turns (a timer, not a microtask), at
most [maxPacketsPerTurn] packets per turn, so a burst never delays the
next capture callback (BLE, mic, socket, WAL) by more than one bounded
slice.

### `_drain()`

### `_decode(Uint8List opus)`

### `_pcmBytes(List<int> samples)`

### `_flush()`

### `_onResult(LivePreviewResult result)`

### `_clearLines()`

### `_noteFirstWord(DateTime now)`

### `dispose()`

## class `_PreviewAudio`
