# `data_export.dart`

<small>`pages/settings/data_export.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/data_export.dart)</small>

## class `DataExport`

"Export All Data": downloads the account's streaming export to a JSON file
under a temporary directory and opens the share sheet.

Lives in Settings > Data & Privacy (D4); the delete-account flow points people
here. [exportInProgress] is true while an export runs, so every row that starts one can show a
spinner and ignore repeat taps.

### `debugClearRetainedExportDirectory()`

### `disposeBytes()`

### `closeCapturedSheet()`

### `closeSheet()`

### `cleanup()`

### `retainForRetry()`

### `showRetryError(void Function() onAction)`

### `_newExportDir(Directory tempRoot)`

### `_deleteQuietly(Directory? directory)`

### `_sanitizedOrigin(BuildContext context, Rect? shareOrigin)`

### `_originOf(BuildContext context)`

## class `_RetainedExportShare`

## class `_ExportProgressContent extends StatelessWidget`

### `build(BuildContext context)`
