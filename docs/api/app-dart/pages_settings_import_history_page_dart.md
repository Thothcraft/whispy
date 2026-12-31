# `import_history_page.dart`

<small>`pages/settings/import_history_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/import_history_page.dart)</small>

## class `ImportJobCountChip`

## class `ImportHistoryPage extends StatefulWidget`

## class `_ImportHistoryPageState extends State<ImportHistoryPage>`

### `initState()`

### `dispose()`

### `_loadJobs()`

### `setState(()`

### `_startPollingIfNeeded()`

### `_refreshJobs()`

### `_showDeleteLimitlessDialog()`

Deleting imported conversations cannot be undone, so it always confirms (contract §4).

### `_buildImportSources()`

### `_buildJobCard(ImportJobResponse job)`

### `_buildShimmerLoading()`

### `_buildImportHistory()`

### `build(BuildContext context)`

## class `_RotatingSyncIcon extends StatefulWidget`

## class `_RotatingSyncIconState extends State<_RotatingSyncIcon> with SingleTickerProviderStateMixin`

### `initState()`

### `dispose()`

### `build(BuildContext context)`

## Functions

### `importStartFailureMessage(AppLocalizations l10n, ImportStartResult result)`

What to tell the user when an import could not start. Rate limits and size limits
get localized copy; another refusal shows the server's own reason (such as an
unsupported file type); server errors keep the generic copy.

### `isImportableFile(String fileName, List<String> allowedExtensions)`

Whether [fileName] ends in one of [allowedExtensions], case aside. Every pick is
checked: a picker showing every file, or a provider that ignores the filter, can
return anything. A name that is only an extension (".srt") has none, as on the server.

### `importJobSourceIcon(ImportJobSource source) => switch (source)`

The icon an import-history row shows for a job's importer, or null for the
Limitless logo (Limitless jobs, including those from before sources were reported).
