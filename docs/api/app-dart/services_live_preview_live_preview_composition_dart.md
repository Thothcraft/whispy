# `live_preview_composition.dart`

<small>`services/live_preview/live_preview_composition.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/live_preview/live_preview_composition.dart)</small>

## Functions

### `composeLivePreview()`

Production wiring: the native engine per platform (iOS
`LivePreviewPlugin.swift`, Android `LivePreviewPlugin.kt`); on Android,
Omi's downloaded Whisper model is the windowed fallback. Other platforms
have no preview controller, so they never declare `local_preview=enabled`.

### `_downloadedWhisper()`

The Whisper model the user already downloaded for on-device transcription,
or null. Never downloads one.
