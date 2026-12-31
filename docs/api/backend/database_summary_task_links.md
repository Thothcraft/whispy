# `database.summary_task_links`

<small>`database/summary_task_links.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/summary_task_links.py)</small>

Owner-scoped summary rows and transactional task-link projection.

Task/Candidate resolution owns the transaction. This module only reads the chosen
row and prepares its conversation patch; it never creates or accepts a task.

## class `SummaryTaskNotFoundError(Exception)`

## class `SummaryTaskConflictError(Exception)`

## class `SummaryTaskRow`

Decorators: `dataclass(frozen=True)`

- **`reference`** = `Any`
- **`conversation_id`** = `str`
- **`structured`** = `dict[str, Any]`
- **`item`** = `ActionItem`
- **`index`** = `int`

### `linked_patch(self, task_id: str) -> dict[str, Any]`

### `proposal(self) -> CandidateCreate`

## Functions

### `read_summary_task_row(uid: str, selected: SummaryTaskReference, *, transaction: Any = None, firestore_client: Any = None) -> SummaryTaskRow`
