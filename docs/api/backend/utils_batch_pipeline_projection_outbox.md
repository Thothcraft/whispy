# `utils.batch_pipeline.projection_outbox`

<small>`utils/batch_pipeline/projection_outbox.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/projection_outbox.py)</small>

Post-commit hints and one elected due-page reader per batch namespace.

**`SCAN_INTERVAL`** = `5.0`

**`COVERAGE_SECONDS`** = `30.0`

**`MAX_SCAN_LAG`** = `60.0`

**`MAX_PENDING`** = `200`

**`ATTEMPT_SECONDS`** = `150.0`

**`OUTCOMES`** = `Counter('omi_batch_pipeline_projection_outbox_total', 'Durable projection scheduling outcomes', ['outcome'])`


## class `ProjectionOutbox`

### `__init__(self, store, projector: Projector, *, clock)`

### `wake(self, entry: dict) -> None`

### `scan(self, limit: int) -> list[rows.DueObligation]`

### `has_coverage(self) -> bool`

### `async deliver(self, key: rows.Obligation) -> None`

`@with_batch_privacy_attempt`

### `async run(self, stop: asyncio.Event) -> None`

**Internal methods**

### `_enqueue(self, key: rows.Obligation, hinted: bool = False) -> None`

### `_fallback() -> None`

`@staticmethod`

### `_assign_or_project(self, key: rows.Obligation, token: str) -> str`

### `async _work(self) -> None`

### `async _discover(self, stop: asyncio.Event) -> None`
