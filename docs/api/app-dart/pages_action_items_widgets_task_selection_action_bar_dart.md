# `task_selection_action_bar.dart`

<small>`pages/action_items/widgets/task_selection_action_bar.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/action_items/widgets/task_selection_action_bar.dart)</small>

## class `TaskSelectionActionBar extends StatefulWidget`

Bottom-anchored selection action bar for the action items page.
Same visual language as `MergeActionBar` for the conversations page —
dark sheet with rounded top corners, slide-up animation, single primary
pill action.

Mounted at the home page's outer Stack so it paints above the bottom
nav bar (mirrors `MergeActionBar`). Selection state lives in
`ActionItemsProvider`. Bulk delete confirms (it cannot be undone); single
deletes elsewhere are immediate with Undo.

## class `_TaskSelectionActionBarState extends State<TaskSelectionActionBar> with SingleTickerProviderStateMixin`

### `initState()`

### `dispose()`

### `build(BuildContext context)`

### `_handleExport(BuildContext context, ActionItemsProvider provider)`

### `_handleDelete(BuildContext context, ActionItemsProvider provider, int taskCount)`

Bulk delete cannot be undone: confirm every time (docs/ux-contract.md §4).
