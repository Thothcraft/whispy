# `conversation_processing.dart`

<small>`providers/conversation_processing.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/conversation_processing.dart)</small>

## extension `_ConversationProcessingLifecycle on ConversationProvider`

Reconcile pending Home rows through the provider's existing page/detail owner.

### `_recordHomeProcessingPage(Iterable<ServerConversation> rows, Map<String, int> revisionsAtStart)`

### `_homeReplacement(ServerConversation row, bool preserveHomeStep)`

Reprocess results explicitly replace the old presentation; ordinary edits retain it.

### `_retainingHomeStep(ServerConversation row)`

Local edits/detail reads may omit the list-only field. Server page replacement
deliberately bypasses this retention so absence still supports older servers.

### `_restoreHomeProcessingProjection(ServerConversation row)`

### `_cancelProcessingPlaceholderTimers()`

### `_syncProcessingReconcileTimer()`

### `_refreshProcessingRows()`

### `_refreshProcessingLifecycle()`

### `_isActiveProcessingStatus(ConversationStatus status)`

### `worker()`

### `_matchesActiveConversationFilters(current))`
