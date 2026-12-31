# `action_item_form_sheet.dart`

<small>`pages/action_items/widgets/action_item_form_sheet.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/action_items/widgets/action_item_form_sheet.dart)</small>

## class `ActionItemFormSheet extends StatefulWidget`

Creates or edits one task. Explicit Cancel and Save; completion (edit mode) applies the moment
it is ticked, like the list's checkbox. Delete is immediate with an Undo toast.

Paints its own sheet surface ([OmiEditSheet]), so it also works under a transparent
`showModalBottomSheet`; prefer [showActionItemFormSheet].

## class `_ActionItemFormSheetState extends State<ActionItemFormSheet>`

### `initState()`

### `dispose()`

### `_saveActionItem()`

### `setState(()`

### `_toggleCompleted(bool value)`

Completion is instant everywhere (the list, Home, here): no Save needed.

### `_selectQuickDate(int days)`

### `_deleteActionItem()`

### `_shareActionItem()`

### `_openDateTimePicker()`

### `_clearDueDate()`

### `_formatDueDateWithTime(DateTime date)`

### `build(BuildContext context)`

## class `DateTimePickerSheet extends StatefulWidget`

Date and time picker for a task's due date (Cancel / Done). Returns the chosen moment.

## class `_DateTimePickerSheetState extends State<DateTimePickerSheet>`

### `initState()`

### `_pickTime()`

### `setState(()`

### `build(BuildContext context)`
