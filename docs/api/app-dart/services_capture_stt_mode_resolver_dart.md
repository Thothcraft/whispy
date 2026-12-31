# `stt_mode_resolver.dart`

<small>`services/capture/stt_mode_resolver.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/stt_mode_resolver.dart)</small>

## enum `SttResolvedPath`

## class `SttModeDecision`

## class `SttModeResolver`

Plan-authoritative STT mode. Reads S16's snapshot; does not re-derive it.

Order (flag on): persisted Custom STT → allowance `blocked` → allowance `managed` →
allowance `on_device` (ready ⇒ synthesize on-device). Every case where the phone cannot
transcribe yet (no snapshot, a transient server reason, model not ready, unsupported codec,
no config) keeps today's Omi socket: the server still enforces the cap there, so the user is
never worse off than with the flag off. A not-ready phone is asked to prepare its model.

The first on-device decision at the cap is persisted as the free plan's phone choice
([PhoneTranscriptionChoice]); from then on the persisted config is honored like any Custom STT
(blocked, never billed, when the phone is not ready) until the reader switches back or upgrades.
The kill switch returns a pinned choice to the Omi socket.

### `debugResetInstance()`

### `_defaultAllowance()`

### `_defaultOnDeviceConfig()`

### `wantsOnDevice(TranscriptionAllowanceSnapshot? allowance)`

True only for an exact `on_device` answer with a real (not transient) reason. An unknown
future mode is not proof of the cap and keeps today's socket.

## Functions

### `customSttPollingSocket(Object? socket)`

### `customSttBufferingFor(Object? socket, [DateTime? now])`

When custom STT is configured, its polling socket keeps buffering audio
locally and retrying instead of tearing the transcription socket down on
every failure (see PurePollingSocket). Surface that local state so the
recording UI can show "offline, buffering" instead of silently showing
"Listening" while nothing is actually being transcribed.
