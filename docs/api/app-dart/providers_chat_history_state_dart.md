# `chat_history_state.dart`

<small>`providers/chat_history_state.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/chat_history_state.dart)</small>

## mixin `ChatHistoryState on ChangeNotifier`

MessageProvider's history and selected server session. Switching never moves an in-flight turn.

### `startFreshChat()`

Clears only the local projection. A server session is allocated on the first send.

### `beginChatTurn()`

### `openChatSession(ChatSessionSummary session)`

Commits a new selection after a successful read; epoch checks discard superseded results.

### `deleteChatSession(String id)`

Caller owns confirmation. Never replace the active projection on a failed delete.

### `loadOlderMessages()`

Prepends older rows without duplicate IDs; the page preserves the reader's scroll anchor.

### `prepareChatSession()`

Single-flight creation is a send prerequisite. Failure must not target the previous chat.

### `nameChatSession()`

Title generation is non-blocking and retryable on a later completed exchange.

### `unawaited(chatSessionsApi.title(id, List.of(messages)).then((result)`

### `setHasCachedMessages(bool value)`

### `setLoadingMessages(bool value)`

### `markPendingAppSwitch()`

### `notifySwitchingChatApp()`

Raises the switch fence as soon as the selection itself changes, instead
of only when the bootstrap read starts: the deliberate pre-read delay in
the drawer's switch handler is otherwise a window where a send would
target the new app while the old app's transcript is still visible.
Call [markPendingAppSwitch] first; the fence clears with the read.

### `_clearPendingAppSwitchFence()`

Drops a raised switch fence when the switch itself is superseded (a turn
started before the bootstrap read, or another flow replaced the thread).
Without this the fence would outlive the switch and block Send forever.

### `setClearingChat(bool value)`

### `setMessagesFromCache()`

### `clearChat()`

### `dispose()`
