# `chat_video_sampler.dart`

<small>`services/chat_video_sampler.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/chat_video_sampler.dart)</small>

## class `SampledChatVideo`

Frames and audio a native sampler wrote to a temp directory for `POST /v2/files/video`.

### `dispose()`

## class `ChatVideoSampler`

`com.omi/chat_video`: AVFoundation on iOS, MediaMetadataRetriever + MediaMuxer on Android.

Same candidate set as the backend and desktop samplers (≤48 frames, ≤4 per second,
384 px). Returns null when the platform has no sampler or the clip can't be read; the
caller then uploads the clip itself and the server samples it.

### `_deleteQuietly(String? path)`

### `sample(File video)`
