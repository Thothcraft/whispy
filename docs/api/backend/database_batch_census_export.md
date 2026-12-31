# `database.batch_census_export`

<small>`database/batch_census_export.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_census_export.py)</small>

Exact per-stock counts and oldest-age readings for the batch census registry.

One pass over ``config.batch_census.ENTRIES``: each stock costs one ``count()``
aggregation and, when the entry has a clock, at most one oldest-row projection
read of that clock field. No document content, transcript, audio reference, uid
or email is read: the oldest read selects only the clock path.

A failure on one stock is isolated. The caller publishes the stocks that
succeeded and counts the failures; a stock that never sampled has no series, so
it can never read as a healthy zero.

This module never writes to Firestore, never transitions state and never creates
an index. Scheduled execution is the only caller.

**`DEFAULT_RPC_TIMEOUT_SECONDS`** = `60.0`

**`MAX_RPC_TIMEOUT_SECONDS`** = `300.0`

**`MAX_WORKERS`** = `4`


## class `StockSample`

One stock's fleet reading. ``oldest_at`` is None when no row carries the clock.

Decorators: `dataclass(frozen=True)`

- **`units`** = `int`
- **`oldest_at`** = `float | None`

## Functions

### `enabled() -> bool`

### `rpc_timeout_seconds() -> float`

### `collection_names(entry: CensusEntry) -> tuple[str, ...]`

### `sample_entry(client: Any, entry: CensusEntry, *, now: float, timeout: float) -> StockSample`

Count and oldest clock for one stock across its stage-scoped collections.

## Internal functions

### `_scope(client: Any, entry: CensusEntry, name: str) -> Any`

### `_resolved(value: object, now: float) -> object`

### `_in_values(value: object) -> list[Any]`

A declared ``in`` filter is a literal sequence; anything else is one value.

### `_filtered(query: Any, entry: CensusEntry, now: float) -> Any`

### `_epoch(value: object) -> float | None`
