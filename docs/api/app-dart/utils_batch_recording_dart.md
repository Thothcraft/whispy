# `batch_recording.dart`

<small>`utils/batch_recording.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/batch_recording.dart)</small>

## enum `PhoneMicSessionMode`

Which capture mode a phone-mic session starts in. Fixed for the whole
session at streamRecording(); there is no mid-session switching.

## class `BatchRecordingInfo`

Metadata parsed from a batch recording filename written by the native layer:

audio_{device}_{codec}_{sampleRate}_{channel}_fs{frameSize}_{timestamp}.bin

Mirrors how the backend `custody upload` pipeline interprets the name:
codec is detected from the `_pcm16_`/`_pcm8_` markers (otherwise opus), the
frame size from `_fs<n>`, and the timestamp from the trailing segment
(milliseconds are normalized to seconds). Kept pure so it can be unit tested.

### `fromFileName(String name)`

Returns null if [name] is not a parseable, finalized batch `.bin` filename
(e.g. a `.bin.part` in-progress file, or an unrelated file).

### `secondsFromFrameCount(int frames)`

Exact duration in seconds from the decoded frame count. Each length-prefixed
frame decodes to [frameSize] samples (the backend uses the same), so the audio
duration is `frames * frameSize / sampleRate` — independent of opus VBR bitrate.
Preferred over [estimateSeconds], which only sees the byte size.

### `estimateSeconds(int sizeBytes)`

Rough duration in seconds from file size — for display/stats only. The
backend recomputes the exact duration from the decoded audio. Accounts for
~16 kbps opus plus the 4-byte per-frame length prefix, or raw PCM rates.
