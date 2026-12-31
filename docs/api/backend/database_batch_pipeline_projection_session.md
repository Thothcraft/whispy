# `database.batch_pipeline_projection_session`

<small>`database/batch_pipeline_projection_session.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_projection_session.py)</small>

One replay-fenced assignment part; cursor advance belongs to the last part.

**`SOURCE_DELETED_JOBS`** = `Counter('omi_batch_pipeline_projection_source_deleted_jobs_total', 'Projection jobs settled without content after source`


## class `FollowupPrivacyProof`

Decorators: `dataclass(frozen=True)`

- **`version`** = `tuple`
- **`ids`** = `frozenset[str]`
- **`client`** = `Any`
- **`expires_at`** = `float`

## class `ProjectionSession`

- **`capture_followup_privacy`** = `False`

### `__init__(self, store: ProjectionStore, segment_id: str, binding: ProjectionBinding, now: float, *, part_index: int | None = None, part_count: int = 1, policy = None)`

### `receipt(self) -> dict`

### `write_receipt(self, transaction, receipt) -> bool`

Write the receipt and return a sibling hold transition for post-commit logging.

### `guard(self, transaction, conversation_ids = ())`

### `prepare(self, transaction, *, replay = True, privacy_deleted = False, privacy_refusal = None, privacy_replay = False)`

### `validate_plan(self, transaction, planned)`

### `persist(self, transaction, planned = None, *, superseded = False, quarantined = False, privacy_deleted = False, silence = False)`

### `persist_empty(self, *, superseded = False, quarantined = False, privacy_deleted = False, silence = False)`

**Internal methods**

### `_prepare_privacy(self, transaction, *, privacy_deleted = False)`

## Functions

### `ready_followup_privacy_ids(segment, binding, job, entry)`

Limit read-only coalescing to ordinary ready receipts with bound hints.

## Internal functions

### `_input_privacy_ids(binding, job, *, detach_source_alias = False)`
