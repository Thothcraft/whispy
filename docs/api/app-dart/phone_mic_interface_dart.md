# `phone_mic_interface.dart`

<small>`phone_mic_interface.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/phone_mic_interface.dart)</small>

## enum `PhoneMicCaptureState`

Native capture state machine, mirrored to Dart on every transition.

## enum `PhoneMicCaptureMode`

Capture sink selector, chosen once per session at start().

- stream: converted PCM16 chunks are forwarded to Dart via onAudioFrame for
realtime transcription (the existing path).
- batch: converted PCM16 chunks are opus-encoded natively and written to
WAL-compatible .bin files on disk; nothing is sent to Dart except state and
onBatchProgress. Used for "transcribe later" offline capture.

## class `PhoneMicHostApi`

## class `PhoneMicFlutterApi`
