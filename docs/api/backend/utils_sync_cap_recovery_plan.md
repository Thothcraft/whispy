# `utils.sync.cap_recovery_plan`

<small>`utils/sync/cap_recovery_plan.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/cap_recovery_plan.py)</small>

Freeze encrypted VAD pieces and lineage before any held-audio dispatch.

## class `PlanFenced(RuntimeError)`

## Functions

### `piece_identity(hold_id: str, path: str, context: dict[str, Any]) -> str`

### `persist_piece(uid: str, hold_id: str, path: str, context: dict[str, Any]) -> dict[str, Any]`

### `async ensure_plan(uid: str, snapshot: Any, row: dict[str, Any], meta: dict[str, Any], directory: Any, prepare_audio: Callable[..., Awaitable[tuple[set, dict, dict, dict]]], save: Callable[..., Awaitable[bool]]) -> tuple[dict[str, dict[str, Any]], dict[str, str], dict[str, dict[str, Any]]]`

### `async stage_piece(uid: str, name: str, entry: dict[str, Any], directory: Any, local_paths: dict[str, str], contexts: dict[str, dict[str, Any]]) -> tuple[str, dict[str, Any]]`
