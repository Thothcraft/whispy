# `capture_group_separation.dart`

<small>`pages/conversation_detail/capture_group_separation.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/capture_group_separation.dart)</small>

## enum `CaptureGroupSeparationPhase`

## class `CaptureGroupSeparationController extends ChangeNotifier`

One separation at a time, with the outcome the recordings sheet shows.

Separation is sticky on the server (the recording is never regrouped), so
the page confirms first and reloads only after the server accepted it.

### `reset()`

### `_set(CaptureGroupSeparationPhase phase, String? recordingId)`

### `dispose()`
