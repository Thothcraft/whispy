# `capture_silence_policy.dart`

<small>`services/capture/capture_silence_policy.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/capture_silence_policy.dart)</small>

## class `UplinkSilenceElapsed extends CaptureEvent`

Timer events are fenced to the recording that armed them, then checked
against the current deadline when the serialized reducer runs.

## class `ResumeSilencePaused extends CaptureEvent`

## class `SilencePauseMarkerStage extends CaptureStage`

## Functions

### `_reduceSilenceResume(CaptureCoordinatorState state, CaptureEnvironment env)`

### `_reduceDevicePause(CaptureCoordinatorState state, CaptureEnvironment env)`
