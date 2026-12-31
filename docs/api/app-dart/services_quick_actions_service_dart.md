# `quick_actions_service.dart`

<small>`services/quick_actions_service.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/quick_actions_service.dart)</small>

## class `QuickActionsService`

### `initialize(BuildContext context)`

### `reset()`

### `updateShortcuts(BuildContext context)`

### `_updateShortcuts(BuildContext context)`

### `_scheduleShortcutRetry(List<ShortcutItem> items, List<(String, String)> projection)`

Re-publishes a failed publication after a short delay. Aborts once a
newer projection owns publication or the attempt budget is exhausted;
any successful publish cancels the pending retry.

### `_handleShortcut(String shortcutType)`

### `_navigateToTasksAndOpenSheet(NavigatorState navigator, BuildContext context)`

### `unawaited(toggle.catchError((Object error, StackTrace stack)`
