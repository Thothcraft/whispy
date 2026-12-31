# `capture_start_errors.dart`

<small>`services/capture/capture_start_errors.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/capture/capture_start_errors.dart)</small>

## class `MicPermissionDenied extends StateError`

The phone recording did not start because the microphone permission is denied. The record
button says so and offers Open Settings instead of a generic error (ux-contract §15, §17.8).
It stays a [StateError] so callers that catch the refused start keep working.
