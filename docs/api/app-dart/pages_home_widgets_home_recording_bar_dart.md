# `home_recording_bar.dart`

<small>`pages/home/widgets/home_recording_bar.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/home/widgets/home_recording_bar.dart)</small>

## class `HomeRecordingBar extends StatefulWidget`

Home's bottom row while this phone records a live conversation: one bar in place of the
Ask Omi bar and the round record button (David, 2026-11-16).

Starting a phone recording keeps the reader on Home; this bar is the confirmation. For the
first [undoWindow] it offers Undo, which discards the recording (no row, nothing processed),
so an accidental tap costs nothing. After that it offers Wrap Up, the same finish as the live
page's. Tapping the rest of the bar opens the live transcript.

## class `_HomeRecordingBarState extends State<HomeRecordingBar>`

### `initState()`

### `dispose()`

### `_undo(CaptureProvider capture)`

### `_wrapUp(CaptureProvider capture)`

Wrap Up is Finish from Home: the same path and the same outcome (ux-contract §17.7). The bar
leaves the tree once the recording stops, so the outcome is shown from Home's context.

### `_open(CaptureProvider capture)`

### `build(BuildContext context)`
