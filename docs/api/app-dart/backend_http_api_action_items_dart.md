# `action_items.dart`

<small>`backend/http/api/action_items.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/http/api/action_items.dart)</small>

## class `ActionItemsApi`

Typed action-items list. Legacy [getActionItems]/[tryGetActionItems] stay for
unmigrated callers; a 503 is distinct here instead of an empty task list.

### `ApiSuccess(:final data, :final truncated) => switch (await parseActionItemsPage(data))`

## Functions

### `parseLegacyActionItemsPage(String body)`

Legacy callers keep their strict envelope/row decoding semantics.

### `deleteActionItem(String actionItemId)`

### `bulkDeleteActionItems(List<String> ids)`

### `shareActionItems(List<String> taskIds)`

### `getSharedActionItems(String token)`

### `acceptSharedActionItems(String token)`

### `batchUpdateActionItems(List<Map<String, dynamic>> items)`

### `syncBatchUpdate(List<Map<String, dynamic>> items)`
