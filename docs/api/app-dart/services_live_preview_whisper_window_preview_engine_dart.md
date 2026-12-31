# `whisper_window_preview_engine.dart`

<small>`services/live_preview/whisper_window_preview_engine.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/live_preview/whisper_window_preview_engine.dart)</small>

## class `WhisperWindowPreviewEngine implements LivePreviewEngine`

Omi's downloaded Whisper model as a windowed pseudo-stream: PCM collects in
a bounded rolling buffer and each full window is transcribed once, one at a
time, as a settled line. Display only; the audio is a preview copy.

A window boundary can split a word, and Whisper runs on the phone's CPU, so
this is the fallback after the OS on-device recognizer.

### `_pump()`

### `unawaited(()`

### `stop()`

## class `FallbackLivePreviewEngine implements LivePreviewEngine`

The OS engine first; if it has none, Omi's downloaded model when present;
otherwise none with the OS engine's reason. Never a cloud recognizer.

### `_attach(LivePreviewEngine engine, LivePreviewStart start)`

### `_detach()`
