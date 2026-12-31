# `database.ports.goals`

<small>`database/ports/goals.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/ports/goals.py)</small>

Typed goals storage contracts, independent of SDK and wire models.

## class `GoalStoreError(RuntimeError)`

## class `GoalNotFoundError(GoalStoreError)`

## class `GoalConflictError(GoalStoreError)`

## class `GoalValidationError(GoalStoreError)`

Request input rejected at the store seam (e.g. an alias merge that makes
the metric contradict itself). Maps to 422 at the route, not 500.

## class `GoalEntity(BaseModel)`

- **`model_config`** = `ConfigDict(extra='allow')`
- **`id`** = `str`
- **`goal_id`** = `str | None`
- **`title`** = `str`
- **`status`** = `str | None`
- **`account_generation`** = `int`
- **`revision`** = `int`

## class `GoalCreate(BaseModel)`

- **`data`** = `dict[str, Any]`

## class `GoalUpdate(BaseModel)`

- **`data`** = `dict[str, Any]`

## class `GoalProgressEventEntity(BaseModel)`

- **`model_config`** = `ConfigDict(extra='allow')`
- **`event_id`** = `str`
- **`goal_id`** = `str`
- **`sequence`** = `int`
- **`created_at`** = `datetime | None`

## class `GoalsTx(Protocol)`

### `get(self, goal_id: str) -> GoalEntity | None`

### `create(self, draft: GoalCreate, *, mutation_id: str | None = None) -> GoalEntity`

### `create_idempotent(self, draft: GoalCreate, *, idempotency_key: str, account_generation: int) -> GoalEntity`

### `update(self, goal_id: str, patch: GoalUpdate, *, expected_revision: int | None = None, mutation_id: str | None = None) -> GoalEntity | None`

### `focus(self, goal_id: str, *, idempotency_key: str, account_generation: int, replacement_goal_id: str | None = None, focus_rank: int | None = None, focus_cap: int = 5) -> GoalEntity`

### `unfocus(self, goal_id: str, *, idempotency_key: str, account_generation: int) -> GoalEntity`

### `transition_lifecycle(self, goal_id: str, *, status: str, relationship_disposition: str, idempotency_key: str, account_generation: int) -> GoalEntity`

### `append_progress_event(self, goal_id: str, event: dict[str, Any], *, idempotency_key: str, account_generation: int) -> GoalProgressEventEntity`

### `update_progress(self, goal_id: str, current_value: float, *, idempotency_key: str | None = None, account_generation: int | None = None) -> GoalEntity | None`

### `delete(self, goal_id: str) -> bool`

### `read_control(self) -> dict[str, Any]`

### `write_control(self, patch: dict[str, Any]) -> None`

### `begin_mutation(self, *, operation: str, idempotency_key: str, account_generation: int, request: dict[str, Any]) -> dict[str, Any] | None`

### `finish_mutation(self, *, operation: str, idempotency_key: str, account_generation: int, request: dict[str, Any], result: dict[str, Any]) -> None`

## class `GoalsRepo(GoalsTx, Protocol)`

Standalone aggregate read views retain the serving module contracts.

### `get_user_goal(self) -> GoalEntity | None`

### `get_user_goals(self, limit: int = 3) -> list[GoalEntity]`

### `get_all(self, *, include_inactive: bool = False, limit: int | None = None) -> list[GoalEntity]`

### `list_progress_events(self, goal_id: str, *, limit: int = 100) -> list[GoalProgressEventEntity]`

### `get_history(self, goal_id: str, *, days: int = 30) -> list[dict[str, Any]]`

### `purge(self, space_id: str) -> int`
