# `TasksPage.swift`

<small>`MainWindow/Pages/TasksPage.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MainWindow/Pages/TasksPage.swift)</small>

## enum `TaskCategory : String, CaseIterable`

## struct `TaskSortOrderSyncFailure : Equatable`

## enum `TaskFilterGroup : String, CaseIterable`

## enum `TaskFilterTag : String, CaseIterable, Identifiable, Hashable`

### `matches(_ task: TaskActionItem)`

Check if a task matches this filter tag

## struct `FilterContext`

Pre-computed context for efficient batch filtering (avoids per-task Calendar calls)

## struct `DynamicFilterTag : Identifiable, Hashable`

Represents a filter tag that was discovered dynamically from task data

### `matches(_ task: TaskActionItem)`

Check if a task matches this dynamic tag

## class `TasksViewModel : ObservableObject`

### `toggleShowCompletedView()`

Mobile-parity view toggle: the Tasks list shows either incomplete (To Do)
or completed (Done) tasks — the only status filter, exactly like the
mobile app's circled-check toggle.

### `getOrderedTasks(for category: TaskCategory)`

Get ordered tasks for a category, using sortOrder when available, falling back to UserDefaults/default sort

### `moveTask(_ task: TaskActionItem, toIndex targetIndex: Int, inCategory category: TaskCategory)`

Move a task within a category

### `moveTaskToFirst(_ task: TaskActionItem, inCategory category: TaskCategory)`

Move a task to first position in category

### `moveTaskToCategory(_ task: TaskActionItem, toIndex index: Int, inCategory targetCategory: TaskCategory)`

Move a task to a specific position, handling cross-category moves by updating due_at

### `getIndentLevel(for taskId: String)`

### `incrementIndent(for taskId: String)`

### `decrementIndent(for taskId: String)`

### `findTask(_ id: String)`

Find a task by ID across all store arrays

### `completeNewlyCreatedTask(id: String)`

Accept a Suggested candidate, then mark the created task complete.
Reloads once more if the first fetch races the accept receipt.

### `moveSelection(_ direction: Int)`

Move keyboard selection up or down

### `handleKeyDown(_ event: NSEvent, chatOpen: Bool = false)`

Handle a key-down event. Returns true if the event was consumed.

### `retrySortOrderSync()`

### `recomputeDisplayCaches()`

Recompute display-related caches when filters or sort change

### `loadMoreFiltered()`

Load more filtered/search results (pagination within already-queried results)

### `loadTasksForFirstUse()`

### `loadTasks()`

### `revealTaskForNavigation(_ task: TaskActionItem)`

### `throttledLoadMoreIfNeeded(currentTask: TaskActionItem)`

Throttled wrapper called from .onAppear — skips if called too recently

### `loadMoreTapped()`

Load-more button action. Reads `displayTasks.last` at execution time
inside the guard, so an empty list (the store can be reset between the
click and this Task running) is a no-op instead of a force-unwrap crash.

### `loadMoreIfNeeded(currentTask: TaskActionItem)`

### `toggleTask(_ task: TaskActionItem)`

### `deleteTask(_ task: TaskActionItem)`

### `deleteTaskWithUndo(_ task: TaskActionItem)`

Delete with undo: saves to undo stack, shows toast, auto-dismisses after 5s

### `undoLastDelete()`

Undo the last delete: pops from stack, restores task

### `removeFromDisplay(_ taskId: String)`

Remove a single task from displayTasks without full recompute

### `createTask(description: String, dueAt: Date?, priority: String?, tags: [String]? = nil)`

### `registerAutomationActions()`

Register task actions on the desktop automation registry so omi-ctl can drive
TASK-01/02/03 headlessly against this genuine, long-lived view model (the one
`ViewModelContainer` owns). Each action routes through the same store / view-model
path the UI uses — create/toggle/delete via the store, reorder via `moveTask` plus
the debounced sortOrder sync (flushed here for a deterministic persistence check) —
and `dump_tasks` reads back from SQLite so callers can prove the write landed.
The caller gates this on `DesktopAutomationLaunchOptions.isEnabled` (never on prod).

### `automationInjectRequeryDuringDrag()`

### `clearTodayDeadlinesForIncompleteTasks()`

### `taskWithClearedDueDate(_ task: TaskActionItem)`

### `updateTaskTags(_ task: TaskActionItem, tags: [String])`

### `contextForInlineCreate() -> (dueAt: Date?, tags: [String])`

Determine context (due date, tags) for a new inline task based on selected task position

### `createInlineTask(description: String, afterTaskId: String?, forceToday: Bool = false)`

Create an inline task below the specified task

## struct `SortOrderSyncOperations : Sendable`

## struct `UndoableAction`

## enum `SelectionScope : Equatable`

## struct `TasksPage : View`

## enum `TasksListItem : Identifiable`

One virtualized item of the tasks list. `tasksListView` flattens every
category into this single item stream so the rows are direct children of
the page's one `LazyVStack`: rows virtualize individually, and no lazy
container ever nests inside a lazy item. The former per-category
`TaskCategorySection` was one lazy item holding an eager stack of ALL its
rows, so nothing below the header could virtualize — leaving the page
materialized and tore down every task row in the profile.

## struct `TaskDragDropModifier : ViewModifier`

Applies .onDrop to a task row for reorder drop targets.
Uses onDrag/onDrop (NSItemProvider) instead of draggable/dropDestination for reliable macOS support.
The .onDrag is handled by the drag handle inside TaskRow to avoid conflicts with swipe gestures.

### `body(content: Content)`

## class `TaskDragItemProvider : NSItemProvider`

NSItemProvider subclass that fires a callback in `deinit`. AppKit releases
the provider when the drag session ends regardless of outcome — successful
drop, drop on dead space, drop outside the window, or escape cancel — so
`deinit` is the most reliable end-of-drag signal. Replaces a prior
NSEvent.addLocalMonitor/addGlobalMonitor approach that didn't fire from
inside the AppKit drag modal loop, leaving the dragged row stuck dimmed.

## struct `TaskDragPreviewSimple : View`

Lightweight drag preview that doesn't hold a TaskActionItem reference

## struct `ChatSessionStatusIndicator : View`

Shows streaming activity or unread dot for a task's chat session.
Appears inline in the TaskRow FlowLayout next to the explicit thread action.

Uses @State + .onReceive instead of @ObservedObject so that only this
specific task's indicator re-renders when coordinator state changes —
not every task row simultaneously (which caused the 822-level layout
traversal on every coordinator publish).

## enum `TaskRowChrome`

Shared leading chrome for categorized task rows and Suggested rows so
checkboxes line up. Categorized rows fill this with the drag handle.

## struct `TaskRow : View`

## struct `DueDateBadgeInteractive : View`

## struct `TagBadgeInteractive : View`

## struct `SourceBadgeCompact : View`

## struct `NewBadge : View`

## struct `TaskCreateSheet : View`

## struct `InlineTaskCreationRow : View`

## struct `KeyboardHintBar : View`
