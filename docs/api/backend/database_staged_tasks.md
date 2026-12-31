# `database.staged_tasks`

<small>`database/staged_tasks.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/staged_tasks.py)</small>

Staged tasks — AI-generated tasks awaiting user promotion to action items.

Collection: users/{uid}/staged_tasks

**`BATCH_LIMIT`** = `500`

**`LEGACY_CONVERSATION_RECOVERY_PAGE_SIZE`** = `50`

**`LEGACY_CONVERSATION_RECOVERY_MAX_CONTENTION_RETRIES`** = `3`


## Functions

### `create_staged_task(uid: str, description: str, **kwargs) -> dict`

`@invalidate_around_write`

Create a staged task.  Deduplicates by normalized description.

Uses the same normalization (``_normalize_description``) as the
promotion-time dedup in ``promote_staged_task`` → an "[screen] Email
John" extraction collapses to an existing "Email John" staged task,
so we don't end up with two staged candidates that resolve to the
same action_item at promotion time.

### `get_staged_tasks(uid: str, limit: int = 100, offset: int = 0) -> List[dict]`

Fetch uncompleted staged tasks ordered by relevance (ascending).

### `get_all_staged_tasks_for_migration(uid: str) -> List[dict[str, Any]]`

Read active and terminal staged rows for idempotent Candidate reconciliation.

### `get_active_staged_tasks_for_compatibility(uid: str) -> List[dict]`

Read every active historical row for complete released compatibility.

### `get_staged_task_for_compatibility(uid: str, staged_id: str) -> Optional[dict]`

Point-read one active historical row without scanning the account.

### `get_top_staged_task_for_promotion(uid: str) -> Optional[dict]`

Select the exact active row that a fenced write-mode promotion will mutate.

### `delete_staged_task(uid: str, task_id: str) -> bool`

`@invalidate_around_write`

### `complete_staged_task_promotion(uid: str, staged_id: str, task_id: str, *, promotion_skipped: Optional[str] = None) -> None`

`@invalidate_around_write`

### `suppress_staged_task_for_terminal_candidate(uid: str, staged_id: str, *, reason: str) -> None`

`@invalidate_around_write`

Close a legacy row whose canonical sidecar is already terminal without creating a task.

### `batch_update_staged_scores(uid: str, scores: List[dict]) -> None`

`@invalidate_around_write`

Update relevance_score for staged tasks in batches of 500.

Pre-filters to active (uncompleted) document IDs so stale/deleted/promoted
task references from the client don't cause NotFound errors on batch.update().

### `promote_staged_task(uid: str, task_id: Optional[str] = None, *, include_staged_id: bool = False, action_item_id: Optional[str] = None, reservation_kind: Optional[str] = None) -> Optional[dict]`

`@invalidate_around_write`

Promote a staged task to an action_item.

When ``task_id`` is given, promote that specific candidate; otherwise promote the
top-scored active staged task (the original behavior). Returns the new (or pre-existing)
action_item dict, or None if there is nothing to promote — no staged tasks exist, or the
given id does not exist or is already promoted/completed. Uses
``database.action_items.create_action_item()`` for consistent field handling.
``action_item_id`` reserves the exact document id for a crash-retried
Candidate write; semantic dedup is honored when it resolves to that id.
An ``existing`` reservation never creates that document if the user has
completed or deleted it after reservation.

Deduplicates against the live ``action_items`` collection: if a user
already has an active (uncompleted, undeleted) action_item with the same
normalized description, the staged task is closed (``completed=True``,
``promotion_skipped='duplicate'``, ``promoted_to`` pointing at the existing
item) and the existing item is returned instead of creating a fresh row.

Without this guard, every conversation that re-mentions the same task is
extracted into a new staged task and promoted into a fresh action_item
document — Firestore allocates a new id on each ``add()``, so the user's
list accumulates 5–6 duplicates per task description over the course of
a few hours of activity.

### `clear_staged_tasks(uid: str) -> int`

`@invalidate_around_write`

Delete all active (uncompleted) staged tasks for a user in one call.

Returns the number deleted. Scoped to completed==False so promotion history
(completed/promoted staged tasks) is preserved.

### `restore_legacy_conversation_items(uid: str, *, limit: int = LEGACY_CONVERSATION_RECOVERY_PAGE_SIZE, cursor: Optional[str] = None, firestore_client = None) -> dict`

`@invalidate_around_write`

Restore rows moved by the retired desktop conversation migration.

Only active ``conversation_migration`` rows qualify. Each row is restored
with an atomic create+delete batch, so an existing action item is never
overwritten; an action item created or restored concurrently wins. Results
are ordered by document ID and cursor-paginated so the client can finish a
large recovery without one request exceeding its Firestore deadline.

## Internal functions

### `_user_col(uid: str, collection: str)`

Shorthand for users/{uid}/{collection}.

### `_commit_batch(batch, count)`

Commit batch if count reaches BATCH_LIMIT; return fresh batch and 0.
