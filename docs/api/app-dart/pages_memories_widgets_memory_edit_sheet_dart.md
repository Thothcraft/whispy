# `memory_edit_sheet.dart`

<small>`pages/memories/widgets/memory_edit_sheet.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/memories/widgets/memory_edit_sheet.dart)</small>

## class `MemoryEditSheet extends StatefulWidget`

Views or edits one memory. Editing has explicit Cancel and Save; leaving with unsaved text asks
first (the [OmiEditSheet] guard). Delete is immediate with an Undo toast.

## class `_MemoryEditSheetState extends State<MemoryEditSheet>`

### `initState()`

### `dispose()`

### `_toggleBaseline()`

### `_delete()`

### `build(BuildContext context)`

### `_handleSave()`

### `setState(()`

## class `_MemoryChip extends StatelessWidget`

### `build(BuildContext context)`

## Functions

### `_categoryLabel(AppLocalizations l10n, MemoryCategory category) => switch (category)`

The category as the filter sheet names it; null hides the chip for a category with no label.
