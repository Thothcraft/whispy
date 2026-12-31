# `database.batch_pipeline_privacy_queries`

<small>`database/batch_pipeline_privacy_queries.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_privacy_queries.py)</small>

Single-field, bounded query builders for batch privacy and retention.

## Functions

### `owner_documents(client: Any, namespace: str, table: str, key: str, *, after: Any = None) -> list`

### `artifacts_by_owner_id(client: Any, namespace: str, uid: str, *, after: Any = None) -> list`

Privacy fallback for receipts whose denormalized owner key is corrupt.

### `predecessor_documents(client: Any, namespace: str, segment_id: str, transaction: Any) -> list`

### `segment_artifacts(client: Any, namespace: str, segment_id: str, transaction: Any) -> list`

### `due_artifacts(client: Any, namespace: str, now: Any, limit: int = 100) -> list`
