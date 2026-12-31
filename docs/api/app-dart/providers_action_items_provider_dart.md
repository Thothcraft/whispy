# `action_items_provider.dart`

<small>`providers/action_items_provider.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/providers/action_items_provider.dart)</small>

## class `ActionItemsProvider extends ChangeNotifier`

### `_preload()`

### `_migrateCategoryOrderFromPrefs()`

One-time migration: convert SharedPreferences taskCategoryOrder to sort_order on items

### `setLoading(bool value)`

### `setFetching(bool value)`

### `_projectTypedList(ApiResult<ActionItemsResponse> result)`

### `_revealNewIncompleteTasks()`

### `loadMoreActionItems()`

### `updateActionItemState(ActionItemWithMetadata item, bool newState)`

Returns whether the change reached the server; the caller decides what to tell the user.

### `updateActionItemStateById(String id, bool newState)`

Update a task linked from a conversation, even when it is outside the current task page.

### `getActionItemById(String id)`

### `updateActionItemDescription(ActionItemWithMetadata item, String newDescription)`

Returns whether the change reached the server; the caller decides what to tell the user.

### `updateActionItemDueDate(ActionItemWithMetadata item, DateTime? dueDate)`

Returns whether the change reached the server; the caller decides what to tell the user.

### `clearTodayDeadlinesForIncompleteTasks()`

### `deleteActionItem(ActionItemWithMetadata item)`

### `stageDeleteActionItem(ActionItemWithMetadata item)`

Hides [item] from the Tasks list and Home at once and holds its server delete until
[commitStagedDelete]; [undoStagedDelete] puts it back where it was. Every single-task delete
goes through this so it can offer Undo (D5) — see `deleteTaskWithUndo`.

### `undoStagedDelete(String id)`

Restores a task hidden by [stageDeleteActionItem]. False when it was not staged (already
committed or restored).

### `commitStagedDelete(String id)`

Deletes a task hidden by [stageDeleteActionItem] on the server. On failure the task comes
back where it was. False when it was not staged.

### `_restoreDeletedItem(ActionItemWithMetadata item, int index)`

### `unawaited(()`

### `receiveSavedTask(String id)`

Read the acknowledged identity, independently of the filtered/cached list.
An old list response cannot overwrite this newer canonical write.

### `_receiveCanonicalTask(ActionItemWithMetadata item)`

### `_deleteAppleReminderIfLinked(ActionItemWithMetadata item)`

Delete the linked Apple Reminder when action item is deleted.

### `updateItemSortOrder(String id, int sortOrder)`

### `updateItemIndentLevel(String id, int indentLevel)`

### `batchUpdateSortOrders(Map<String, int> updates)`

### `_flushSortUpdates()`

### `_flushIndentUpdates()`

### `_findAndUpdateItemState(String itemId, bool newState)`

### `_findAndUpdateItemDescription(String itemId, String newDescription)`

### `toggleCompletedActionItems()`

### `toggleShowCompletedView()`

### `setDateRangeFilter(DateTime? startDate, DateTime? endDate)`

### `clearDateRangeFilter()`

### `_resetTaskQueryPages()`

### `refreshActionItems()`

### `forceRefreshActionItems()`

Force refresh bypassing debounce

### `_fetchNewActionItems()`

### `startSelection()`

### `endSelection()`

### `selectItem(String itemId)`

### `deselectItem(String itemId)`

### `selectAllItems()`

### `selectAllItemsFromTab(int tabIndex)`

### `clearSelection()`

### `clearUserData()`

### `isItemSelected(String itemId)`

### `deleteActionItems(List<ActionItemWithMetadata> items)`

Deletes a whole section (for example every completed task) in one batch request.
Returns true only when the server deleted every row; rejected rows are already back.

### `clearCompletedItems()`

### `startSelectionWithItem(String itemId)`

### `setSearchQuery(String query)`

### `clearSearchQuery()`

### `bulkExportSelected(BuildContext context, TaskIntegrationApp platform)`

Fan-out export of every currently selected item to [platform].
Snackbar feedback is posted via [context]; selection mode exits when done.

### `dispose()`
