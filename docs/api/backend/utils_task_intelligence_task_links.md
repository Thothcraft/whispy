# `utils.task_intelligence.task_links`

<small>`utils/task_intelligence/task_links.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/task_intelligence/task_links.py)</small>

Server-side task/workstream goal-link invariant seam owned concretely by Ticket 04.

## class `WorkstreamGoalResolver(Protocol)`

### `__call__(self, uid: str, workstream_id: str) -> Optional[str]`

## class `GoalExistenceResolver(Protocol)`

### `__call__(self, uid: str, goal_id: str) -> bool`

## class `TaskLinkValidationError(ValueError)`

## class `TaskLinkResolverUnavailableError(TaskLinkValidationError)`

## Functions

### `register_workstream_goal_resolver(resolver: WorkstreamGoalResolver) -> None`

### `register_goal_existence_resolver(resolver: GoalExistenceResolver) -> None`

### `clear_workstream_goal_resolver() -> None`

### `validate_task_links(uid: str, *, goal_id: Optional[str], workstream_id: Optional[str]) -> None`

## Internal functions

### `_default_goal_exists(uid: str, goal_id: str) -> bool`
