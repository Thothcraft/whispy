# `database.jobstore.serving_parity`

<small>`database/jobstore/serving_parity.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/jobstore/serving_parity.py)</small>

Counts-only comparisons of actual serving methods; never executes a claim or wake.

Frozen callers require ``match``. Live observations re-read both sides once; a
changing pair is ``unknown``, not evidence of parity. No payloads enter metrics.
Transaction queries run without flush(), so this cannot become a second writer.

**`STORE_QUERIES`** = `frozenset({'due', 'protected_retries', 'oldest', 'oldest_retry', 'oldest_admissible_ready', 'ready_for_capacity', 'contr`

**`TRANSACTION_QUERIES`** = `frozenset({'get', 'get_existing', 'first_pending', 'pending_page', 'first_ready_pending', 'fresh_first_pending', 'fresh_`

**`SERVING_PARITY_TOTAL`** = `Counter('omi_jobstore_serving_parity_total', 'Actual serving-query comparisons; unknown is not a pass.', ['query', 'outc`


## class `ServingParityOutcome(StrEnum)`

``omi_jobstore_serving_parity_total{outcome}``; ``unknown`` and ``error`` are not a pass.

- **`UNKNOWN`** = `'unknown'`
- **`MATCH`** = `'match'`
- **`MISMATCH`** = `'mismatch'`
- **`ERROR`** = `'error'`

## class `_ParityPostgresStore(PostgresStore)` *(internal)*

The serving implementation with bounded read connections and no writer dispatch.

- **`read_connection`** = `_read_conn`

### `__init__(self, source: PostgresStore, budget_s: float)`

### `projection_finish_backfill_complete(self) -> bool`

### `projection_followup_backfill_complete(self) -> bool`

**Internal methods**

### `_read_conn(self)`

`@contextmanager`

## Functions

### `query_value(store, query: str, args: tuple, kwargs: dict, *, transaction: bool, budget_s: float)`

### `compare_serving_query(primary, shadow, query: str, *args: Any, transaction: bool = False, budget_s: float = 0.2, **kwargs: Any) -> str`

Compare full ordered results and cursors on a stable pair. Errors fail closed.

Two immediate observations bound the stability recheck. This is source proof
machinery; it does not certify a ten-second live convergence/lag gate.
