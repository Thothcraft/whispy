# `mic_arbiter.dart`

<small>`services/mic/mic_arbiter.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/mic/mic_arbiter.dart)</small>

## class `MicArbiter`

Single-owner token shared by every microphone stack (flutter_sound and the
native iOS recorder), so two stacks can never hold the mic — and fight over
the AVAudioSession — at the same time.

### `tryAcquire(String owner)`

### `release(String owner)`

## class `ArbitratedMic implements IMicRecorderService`

Decorator gating an [IMicRecorderService] behind a shared [MicArbiter].
Contention throws a [StateError], mirroring [MicRecorderService]'s existing
"Recorder is recording" throw — but consistently across both stacks.

### `stop()`

### `probeStallAfterForeground()`
