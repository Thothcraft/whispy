# `database.batch_pipeline_projection_outbox`

<small>`database/batch_pipeline_projection_outbox.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_projection_outbox.py)</small>

Revisioned scheduling metadata on the canonical result log.

Only the projection state machine decides whether an effect landed. These
fields claim and schedule delivery of that existing work.

**`KIND_FIELD`** = `'projection_outbox_kind'`

**`DUE_FIELD`** = `'projection_outbox_due_at'`

**`TOKEN_FIELD`** = `'projection_outbox_token'`

**`REASON_FIELD`** = `'projection_outbox_reason'`

**`KIND`** = `'project_conversation_v1'`

**`PATCH_FIELDS`** = `frozenset({DUE_FIELD, TOKEN_FIELD, REASON_FIELD})`

**`RUNNABLE`** = `frozenset({'pending', 'persisted', 'ready'})`

**`CLAIM_SECONDS`** = `180.0`

**`RETRY_DELAYS`** = `{'predecessor': 10.0, 'claim_busy': 10.0, 'contention': 10.0, 'incomplete': 60.0, 'blocked': 60.0, 'retry': 60.0}`


## class `Obligation`

Decorators: `dataclass(frozen=True)`

- **`segment_id`** = `str`
- **`revision`** = `int`

## class `DueObligation`

Decorators: `dataclass(frozen=True)`

- **`key`** = `Obligation`
- **`due_at`** = `float`

## Functions

### `due_obligation(segment_id: str, row: dict[str, Any]) -> DueObligation | None`

### `holds_claim(row: dict, key: Obligation, token: str, now: float) -> bool`

### `covered(segment_id: str, row: dict) -> bool`

### `metadata(due, token, reason) -> dict`

### `arm(row: dict, now: float) -> dict`

### `validate_batch_patch(table: str, fields: dict[str, Any]) -> None`

### `disposition(row: dict) -> str | None`

### `followup_due_at(row: dict, now: float) -> float`

### `claim(store, key: Obligation, clock) -> str | None`

### `settle(store, key: Obligation, token: str, clock, outcome: str) -> str | None`
