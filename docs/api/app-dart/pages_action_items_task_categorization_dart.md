# `task_categorization.dart`

<small>`pages/action_items/task_categorization.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/action_items/task_categorization.dart)</small>

## enum `TaskCategory`

Task list buckets for the action items page.

This is the app's `separate_overdue` model: past-due tasks get their own
Overdue bucket, and tasks with no due date created more than 7 days ago age
into Overdue too. macOS and Windows use the `fold_overdue` model instead
(past-due folds into Today, no aging rule). Both models are pinned per case
by the shared fixtures in `contracts/parity/task_due_buckets.json`; changing
the rule here means editing that fixture in the same PR.

## class `TaskCategorizationList extends ListBase<ActionItemWithMetadata>`

Provider-owned task membership. Rows are immutable generated DTOs, so every
change relevant to categorization passes through a list mutation. Tracking
those writes avoids scanning a 500-task snapshot just to validate a cache.

### `length(int value)`

### `add(ActionItemWithMetadata element)`

### `addAll(Iterable<ActionItemWithMetadata> iterable)`

### `insert(int index, ActionItemWithMetadata element)`

### `insertAll(int index, Iterable<ActionItemWithMetadata> iterable)`

### `_cached(bool completed, DateTime now)`
