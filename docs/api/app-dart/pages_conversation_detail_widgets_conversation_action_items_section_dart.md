# `conversation_action_items_section.dart`

<small>`pages/conversation_detail/widgets/conversation_action_items_section.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversation_detail/widgets/conversation_action_items_section.dart)</small>

## class `ActionItemMeta`

What one action-item row says under its description. Every field is absent rather than
"Unknown": a row with no owner and no due date has no metadata line at all.

The same layout as the Mac (`ConversationActionItemRow`) and the web share page: the item,
then owner and due date on one line, then the context on its own line.

### `searchableTexts(ActionItem item)`

The row's text a Summary-tab search can match, in display order: the
description, the owner's displayed name (never the localized "You" and
never an email shape) and the context. Due labels are formatted per
locale and stay out of both the count and the highlighting.

## class `ConversationActionItemTaskSession`

Owns task identity for one open conversation detail. The stable idempotency key protects a
retry after a lost create response, while the recorded task id makes later toggles update the
same task. Both survive page sessions: the key is derived from the conversation and the item's
content identity, and the task link is persisted, so navigating away or restarting can neither
unlink a promoted item nor mint a duplicate task.

### `_decodeTaskIds(String? raw)`

### `_readStoredTaskIds(String storageKey)`

### `_writeStoredTaskIds(String storageKey, Map<String, String> taskIds)`

### `_rememberTaskId(String identity, String taskId)`

## class `ConversationActionItemsSection extends StatefulWidget`

The note's action items, after its sections: the mobile twin of the Mac's Action Items card.
Read-only here; promoting an item or ticking it off happens in Tasks. Absent when the note has
none.

## class `_ConversationActionItemsSectionState extends State<ConversationActionItemsSection>`

### `_scrollToCurrentSearchResult()`

### `_setCompleted(ActionItem item, int index, bool value)`

### `_addToTasks(ActionItem item, int index)`

### `setState(()`

### `_openTask(ActionItem item, int index)`

### `build(BuildContext context)`

### `Builder(builder: (context)`

## class `_ActionItemRow extends StatelessWidget`

### `build(BuildContext context)`

## class `_OwnerInitials extends StatelessWidget`

A small initials disc, coloured like the person's avatar elsewhere.

### `build(BuildContext context)`

## Functions

### `conversationActionItemSearchMatchCount(List<ActionItem> items, String query)`

The Summary tab's search result count includes the section's rows: the
page adds this to the note's own matches so `n/m` covers the action items
the tab renders. Deleted rows are not rendered and do not count.
