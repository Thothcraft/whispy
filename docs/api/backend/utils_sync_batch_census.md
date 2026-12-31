# `utils.sync.batch_census`

<small>`utils/sync/batch_census.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/batch_census.py)</small>

Scheduler-owned census pass: sample every registered stock, then publish gauges.

The scheduler endpoint is the only caller. One entry at a time is dispatched to
the shared ``db_executor`` behind a small semaphore: concurrency is bounded and
no ad-hoc thread pool is created. Gauges are published in the process that runs
this pass, so GMP sees one replica with fresh values and the others with no
series (or an older observation timestamp). Alerts read the newest observation,
never a sum across replicas.

**`OUTCOME_OK`** = `'ok'`

**`OUTCOME_PARTIAL`** = `'partial'`

**`OUTCOME_DISABLED`** = `'disabled'`

**`CONCURRENCY`** = `4`


## Functions

### `async snapshot(*, firestore_client: Any = None, now: float | None = None, timeout: float | None = None, concurrency: int = CONCURRENCY, entries: tuple[CensusEntry, ...] = ENTRIES) -> dict[str, Any]`

One census pass. Returns counts-only metadata; no uid or content.

## Internal functions

### `_firestore_client() -> Any`

### `_prepare(firestore_client: Any) -> tuple[Any, float]`

Sync leaf: kill switch, client and RPC budget, off the event loop.

Reading the switch and the budget here keeps them at the call boundary
instead of snapshotted at import, and keeps the async coordinator free of
module-level config calls that the async-blocker gate cannot classify.
A disabled census keeps the configured budget so the return type stays one
shape; the caller never samples in that case.

### `_sample(client: Any, entry: CensusEntry, moment: float, budget: float) -> Any`
