# `capture_recordings.dart`

<small>`pages/conversation_detail/widgets/capture_recordings.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/widgets/capture_recordings.dart)</small>

## class `CaptureRecordingsChip extends StatelessWidget`

The end of the header's facts for an event several devices recorded: the
devices as a small overlapping stack plus a count. Opens the recordings sheet.

### `build(BuildContext context)`

## class `CaptureRecordingsSheet extends StatelessWidget`

### `build(BuildContext context)`

### `_row(BuildContext context, CaptureRecording recording)`

## Functions

### `captureRecordingTimeWindow(BuildContext context, CaptureRecording recording)`

"1:57 PM – 2:59 PM", or the start alone when the recording has no end.

### `captureRecordingLabel(BuildContext context, CaptureRecording recording)`

"Desktop · 1:57 PM – 2:59 PM": the name a confirmation uses for one recording.

### `confirmCaptureRecordingSeparation(BuildContext context, CaptureRecording recording)`

"Separate this recording?" — separation is sticky on the server, so it always asks.
