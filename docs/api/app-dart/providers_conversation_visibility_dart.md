# `conversation_visibility.dart`

<small>`providers/conversation_visibility.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/conversation_visibility.dart)</small>

## extension `_ConversationVisibility on ConversationProvider`

Visibility is reconciled across canonical, search and grouped projections.

### `_matchesActiveConversationFilters(ServerConversation conversation)`

### `_updateConversationProjections(ServerConversation conversation)`

### `_restoreDeletedConversation(ServerConversation conversation)`

Puts a row hidden by [deleteConversationLocally] back in the list and in Siri: on Undo, and when
the server refuses or fails the DELETE, since the conversation then still exists.

### `_replaceBridgedProjections(String donorId, ServerConversation survivor)`
