# `database.cells.adapters.goals`

<small>`database/cells/adapters/goals.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/cells/adapters/goals.py)</small>

Cell-backed goals domain operations; writes use the shared cell flush.

## class `CellGoals(WorkflowRepo)`

- **`domain`** = `'goals'`
- **`entity_type`** = `GoalEntity`
- **`collection`** = `'goals'`
- **`generation_error`** = `GoalConflictError`

### `get(self, goal_id: str) -> GoalEntity | None`

`@atomic`

### `create(self, draft: GoalCreate, *, mutation_id: str | None = None) -> GoalEntity`

`@atomic`

### `create_idempotent(self, draft: GoalCreate, *, idempotency_key: str, account_generation: int) -> GoalEntity`

`@atomic`

### `get_user_goal(self) -> GoalEntity | None`

`@atomic`

### `get_user_goals(self, limit: int = 3) -> list[GoalEntity]`

`@atomic`

### `get_all(self, *, include_inactive: bool = False, limit: int | None = None) -> list[GoalEntity]`

`@atomic`

### `update(self, goal_id: str, patch: GoalUpdate, *, expected_revision: int | None = None, mutation_id: str | None = None) -> GoalEntity | None`

`@atomic`

### `focus(self, goal_id: str, *, idempotency_key: str, account_generation: int, replacement_goal_id: str | None = None, focus_rank: int | None = None, focus_cap: int = 5) -> GoalEntity`

`@atomic`

### `unfocus(self, goal_id: str, *, idempotency_key: str, account_generation: int) -> GoalEntity`

`@atomic`

### `transition_lifecycle(self, goal_id: str, *, status: str, relationship_disposition: str, idempotency_key: str, account_generation: int) -> GoalEntity`

`@atomic`

### `append_progress_event(self, goal_id: str, event: dict[str, Any], *, idempotency_key: str, account_generation: int) -> GoalProgressEventEntity`

`@atomic`

### `list_progress_events(self, goal_id: str, *, limit: int = 100) -> list[GoalProgressEventEntity]`

`@atomic`

### `update_progress(self, goal_id: str, current_value: float, *, idempotency_key: str | None = None, account_generation: int | None = None) -> GoalEntity | None`

`@atomic`

### `get_history(self, goal_id: str, *, days: int = 30) -> list[dict[str, Any]]`

`@atomic`

### `delete(self, goal_id: str) -> bool`

`@atomic`

### `read_control(self) -> dict[str, Any]`

`@atomic`

### `write_control(self, patch: dict[str, Any]) -> None`

`@atomic`

### `begin_mutation(self, *, operation: str, idempotency_key: str, account_generation: int, request: dict[str, Any]) -> dict[str, Any] | None`

`@atomic`

### `finish_mutation(self, *, operation: str, idempotency_key: str, account_generation: int, request: dict[str, Any], result: dict[str, Any]) -> None`

`@atomic`

### `purge(self, space_id: str) -> int`

`@atomic`

**Internal methods**

### `_history_date_str(self, now: datetime) -> str`
