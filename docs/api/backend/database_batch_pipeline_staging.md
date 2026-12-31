# `database.batch_pipeline_staging`

<small>`database/batch_pipeline_staging.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_staging.py)</small>

Reap abandoned pre-admission staging without expiring accepted audio.

**`ORPHAN_GRACE`** = `timedelta(hours=2)`


## Functions

### `artifact_id(segment_id: str, uri: str) -> str`

### `unsettled(client: Any, namespace: str, before: datetime, limit: int = 100) -> list[str]`

### `reap(store: Any, now: datetime, *, limit: int = 100) -> int`

### `reap_one(store: Store, key: str, now: datetime) -> bool`
