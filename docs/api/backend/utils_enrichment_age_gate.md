# `utils.enrichment.age_gate`

<small>`utils/enrichment/age_gate.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/enrichment/age_gate.py)</small>

Reversible durable parking of historical enrichment, without deleting debt.

**`REASON`** = `'age_gate_72h'`


## Functions

### `max_age_seconds() -> float`

### `timestamp(value) -> float | None`

### `expired(row, created_at = None, *, now: float) -> bool`

### `parked(row) -> bool`

### `park_row(row, *, now: float)`

### `conversation_created_at(row, client)`

### `park_if_expired(row_id: str, token: str | None, *, now: float | None = None, client = None) -> bool`

CAS park only this unleased wake. True means it is durably parked.

Created time is immutable scheduling metadata. No transcript or account
profile is read. A missing timestamp cannot prove that work is historical.
