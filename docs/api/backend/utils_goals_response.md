# `utils.goals_response`

<small>`utils/goals_response.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/goals_response.py)</small>

## Functions

### `parse_response_datetime(value, fallback: datetime) -> datetime`

### `response_float(value, fallback: float) -> float`

### `response_bool(value, fallback: bool) -> bool`

### `response_int(value, fallback: int) -> int`

### `normalize_goal_response(goal: dict) -> dict`

### `normalize_goal_history_entry(entry: dict) -> dict`

### `list_developer_goals(uid: str, *, limit: int, include_inactive: bool, goals_db, response_model, logger) -> list[dict]`

Fetch, normalize, and validate developer goal rows at the router boundary.
