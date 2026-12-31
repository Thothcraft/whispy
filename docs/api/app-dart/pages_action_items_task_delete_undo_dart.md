# `task_delete_undo.dart`

<small>`pages/action_items/task_delete_undo.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/action_items/task_delete_undo.dart)</small>

## Functions

### `deleteTaskWithUndo(BuildContext context, ActionItemsProvider provider, ActionItemWithMetadata item)`

Deletes [item] at once and offers Undo (docs/ux-contract.md §4, D5): no confirmation dialog.

The task disappears from the Tasks list and Home immediately; the server delete runs when the
toast closes without Undo (timed out, swiped away or replaced by the next toast). A failed
server delete puts the task back and says so. Resolves `true` when the task was deleted.

Every single-task delete — list swipe, long-press menu, the edit sheet, the task rows in a
conversation — should go through here so they all behave the same. Safe to call from a sheet
or row that is about to go away: the toast is shown synchronously and later feedback goes to
the navigator's context.
