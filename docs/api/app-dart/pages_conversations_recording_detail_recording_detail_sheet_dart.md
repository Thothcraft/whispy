# `recording_detail_sheet.dart`

<small>`pages/conversations/recording_detail/recording_detail_sheet.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversations/recording_detail/recording_detail_sheet.dart)</small>

## class `_RecordingDetailSheet extends StatefulWidget`

## class `_RecordingDetailSheetState extends State<_RecordingDetailSheet>`

### `initState()`

### `didChangeDependencies()`

### `dispose()`

### `_loadWaveform()`

### `setState(()`

### `_normalize(List<double>? data)`

### `build(BuildContext context)`

### `seek(double dx)`

### `_preparingOverlay(BuildContext context)`

### `_buildMenu(BuildContext context, LocalRecordingsProvider provider, LocalRecording rec)`

### `_menuItem(String value, IconData icon, String label, Color color)`

### `_handleTranscribe(LocalRecordingsProvider provider, LocalRecording rec)`

### `_confirmDelete(BuildContext context, LocalRecordingsProvider provider, LocalRecording rec)`

### `_showFileDetailsDialog(BuildContext context, LocalRecording rec)`

### `_detailRow(String label, String value)`

### `_formatBytes(int bytes)`

## Functions

### `showRecordingDetailSheet(BuildContext context, LocalRecording recording)`

Floating bottom sheet for a batch/offline recording — playback (waveform +
scrub + transport), the primary "Sync now" (transcribe → conversation)
action, and share / details / delete. Replaces the old full-page detail.
