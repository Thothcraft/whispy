# `task_suggestions_controller.dart`

<small>`providers/task_suggestions_controller.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/task_suggestions_controller.dart)</small>

## class `TaskSuggestionsController extends ChangeNotifier`

Presentation state only. Candidate acceptance remains the sole task creation authority.
Owned and reset by ActionItemsProvider, including while a request is outstanding.

### `load()`

### `_load()`

### `accept(TaskSuggestion item)`

### `retrySaved(String id)`

### `_hydrate(String id, int epoch)`

### `dismiss(TaskSuggestion item)`

### `addSummaryTask(String conversationId, int index, String expectedDescription)`

A separate reader gesture prepares and then accepts the server's stored summary row.
Desktop-origin summaries only: phone extraction already writes its admitted tasks.

### `reset()`

### `_notify()`

### `dispose()`
