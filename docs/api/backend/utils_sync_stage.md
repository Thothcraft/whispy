# `utils.sync.stage`

<small>`utils/sync/stage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/stage.py)</small>

Strict runtime stage boundary for shared sync persistence and task routes.

## class `InvalidSyncStage(ValueError)`

Sync state cannot be addressed without an explicit known stage.

## Functions

### `current_stage() -> str`

### `production_stage() -> bool`

### `nonproduction_stage() -> bool`

### `redis_key(key: str) -> str`

### `collection_name(name: str) -> str`

### `require_http_stage() -> None`
