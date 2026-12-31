# `conversation_task_presence_provider.dart`

<small>`providers/conversation_task_presence_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/conversation_task_presence_provider.dart)</small>

## class `ConversationTaskPresenceProvider extends ChangeNotifier`

One bounded, account-owned presence reader shared by all visible Home rows.
Canonical task mutations and conversation refreshes invalidate it; summary
suggestions never authorize a badge. Failures stay unknown and retryable.

### `bind(ConversationProvider conversations, ActionItemsProvider tasks)`

### `_conversationChanged()`

### `_tasksChanged()`

### `request(String id)`

### `invalidate()`

### `_schedule()`

### `_drain()`

### `_clear()`

### `dispose()`

## extension `on ConversationProvider`
