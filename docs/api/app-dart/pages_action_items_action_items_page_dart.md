# `action_items_page.dart`

<small>`pages/action_items/action_items_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/action_items/action_items_page.dart)</small>

## class `ActionItemsPage extends StatefulWidget`

## class `_ActionItemsPageState extends State<ActionItemsPage> with AutomaticKeepAliveClientMixin`

### `scrollToTop()`

### `initState()`

### `_loadTaskGoalLinks()`

### `setState(()`

### `_pruneTaskGoalLinks()`

Remove task-goal links where the goal no longer exists

### `_getGoalTitleForTask(ActionItemWithMetadata item)`

### `dispose()`

### `_onScroll()`

### `_onActionItemCompleted()`

### `_buildFab()`

### `_buildPageHeader(ActionItemsProvider provider)`

### `_buildOverflowMenu(ActionItemsProvider provider)`

### `_buildNoSearchResultsContent()`

### `_getCategoryTitle(BuildContext context, TaskCategory category)`

### `_getDefaultDueDateForCategory(TaskCategory category)`

### `_updateTaskCategory(ActionItemWithMetadata item, TaskCategory newCategory)`

A drop into another section moves the task at once; a save that fails moves it back and says
so, with Try Again (T3).

### `_confirmClearCompleted(ActionItemsProvider provider, List<ActionItemWithMetadata> items)`

Deleting a whole section at once cannot be undone: confirm every time (contract §4).

### `_getIndentLevel(ActionItemWithMetadata item)`

### `_incrementIndent(String itemId)`

### `_decrementIndent(String itemId)`

### `_getOrderedItems(TaskCategory category, List<ActionItemWithMetadata> items)`

### `_deleteTask(ActionItemWithMetadata item)`

Every single-task delete: immediate, with Undo (D5).

### `build(BuildContext context)`

### `_buildLoadingState()`

### `_buildEmptyTasksList(ActionItemsProvider provider)`

### `_buildEmptyTasksContent()`

### `findIndex(Key key)`

### `_buildSectionEnd(TaskCategory category)`

### `_setHoveredCategory(TaskCategory? category)`

### `_visibleDescendantIds(ActionItemWithMetadata parent, List<ActionItemWithMetadata> categoryItems)`

Walks the displayed [categoryItems] forward from [parent] and returns
every contiguous descendant — rows with strictly greater indent_level,
stopping at the first sibling/ancestor. The data model is flat (no
parent_id), so the page is the right layer to compute this: it owns the
category-grouped display order; the provider does not.

### `_toggleCompleted(ActionItemsProvider provider, ActionItemWithMetadata item)`

### `_showTaskMenu(ActionItemWithMetadata item, List<ActionItemWithMetadata> categoryItems)`

Long-press menu: the same shape as memories and conversations, with Select for multi-select
and the indent controls that used to hide behind a swipe.

### `_exportPlatformLabel(String platform)`

### `_showEditSheet(ActionItemWithMetadata item)`

## class `_SectionCount extends StatelessWidget`

The count beside a section header, read out as "3 tasks" rather than a bare number.

### `build(BuildContext context)`

## class `_SectionHeaderTapTarget extends StatelessWidget`

A tappable part of a task section header.

Section headers are one 12pt line of text, which made the collapse chevrons
~19pt targets and the "clear completed" ✕ a 14pt one. A task row starts 4pt
below the line, so there is no room to grow a target downwards. Instead the
header's vertical padding moves inside each child ([_sectionHeaderLinePadding])
and the tappable ones own it, plus [reach] of width on the side that faces
the header's Spacer. The child stays where it was on the text line and
nothing in the list moves; the target becomes the header's full 36pt height.

### `build(BuildContext context)`

## class `_TaskSection`
