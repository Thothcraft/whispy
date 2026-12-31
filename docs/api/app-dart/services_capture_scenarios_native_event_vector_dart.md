# `native_event_vector.dart`

<small>`services/capture/scenarios/native_event_vector.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/scenarios/native_event_vector.dart)</small>

## enum `NativeCaptureEventKind`

Event kinds, one per `PhoneMicFlutterApi` method.

## class `NativeCaptureEvent`

## class `NativeEventVector`

A replayable vector: an ordered sequence of native events with deterministic
synthetic audio. Revisions are immutable — change content, bump revision.

### `synthesizePcmFrame(int frameIndex)`

Deterministic synthetic PCM16 mono-16k frame (320 bytes = 10ms).

Sample values come from a per-frame seeded 16-bit LCG — no random source,
no customer audio, identical bytes on every host and run. The first byte
of each frame carries the frame index mod 256 so injected audio is
traceable through WAL files and upload records after replay.
