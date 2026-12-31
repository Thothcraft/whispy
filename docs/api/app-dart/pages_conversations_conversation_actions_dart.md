# `conversation_actions.dart`

<small>`pages/conversations/conversation_actions.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversations/conversation_actions.dart)</small>

## enum `ConversationRowAction`

The actions a conversation row's long-press offers.

## Functions

### `deleteConversationsWithUndo(BuildContext context, List<ServerConversation> conversations)`

Removes [conversations] from the list now, offers Undo for 5 s, and sends the server DELETE when
the toast closes without Undo (or when the provider's pending window runs out first).

[context] only needs a `ScaffoldMessenger` and the providers above it; after a page pops, pass a
context that outlives it (for example `Navigator.of(context).context`).

### `reportFailure()`

### `confirmAndDeleteSelectedConversations(BuildContext context)`

Deletes the selected conversations after one confirmation. A bulk delete is always confirmed
(never "Don't ask again"); it is still backed by Undo.

### `moveSelectedConversationsToFolder(BuildContext context)`

Moves the selected conversations into a folder the reader picks, then leaves selection mode.

### `shareConversation(BuildContext context, ServerConversation conversation)`

Shares [conversation]'s link, the same way the conversation page does: a private conversation
first asks ("Anyone with the link can view"), becomes shared, and goes back to private when the
share sheet is dismissed without sharing.

### `moveConversationToFolder(BuildContext context, ServerConversation conversation)`

Moves one conversation into a folder the reader picks.

### `showConversationRowRecordings(BuildContext context, ServerConversation conversation)`

The recordings of a grouped row's event, in the same sheet the conversation page uses: a row opens
that recording's conversation; Separate… confirms, separates and reloads the list.

### `separateFromConversationRow(BuildContext context, ServerConversation conversation)`

Separate… from a grouped row. With one other recording it asks the page's "Separate this
recording?" and separates it; with several, the recordings sheet lets the reader pick which.

### `_openRowRecording(BuildContext context, ConversationProvider list, CaptureRecording recording)`
