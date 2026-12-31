# `audio_source.dart`

<small>`services/audio_sources/audio_source.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/audio_sources/audio_source.dart)</small>

## class `WalFrame`

A single audio frame ready for WAL ingestion.

[payload] contains headerless audio bytes (source-specific headers stripped).
[syncKey] is used by WAL to match frames for sync tracking.

## class `FrameSyncKey`

Key for matching WAL frames during sync.
Uses content-based equality so WAL can match frames without knowing source details.

## class `AudioSource`

Abstract audio source that produces WAL-ready frames from raw hardware bytes.

Both phone mic and BLE device implement this abstraction, encapsulating
source-specific details (header format, frame size, buffering) so that
WAL and CaptureProvider don't need source-specific knowledge.
