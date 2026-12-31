# `routers.enrichment`

<small>`routers/enrichment.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/enrichment.py)</small>

Enrichment consumer route ``POST /v2/enrichment/run`` (contracts (a), (d)).

A Cloud Tasks wake for one ``sync_reprocess_outbox`` row. The row is the state: the task carries only
``{"kind", "key", "task_token"}``, the same payload the legacy ``/v2/sync-jobs/run`` binding delivers, so
rows bound to either handler drain (contract (b) invariant 7). Responses follow contract (d) only:
200 for consumed deliveries, 409 ``retry`` for expected retries, 400 for a malformed task, and 500 only for
an unexpected exception.

**`_KINDS`** = `{'enrichment', 'sync_reprocess', 'batch_final_pass'}`

**`SLOW_DELIVERY_SECONDS`** = `120.0`

**`DELIVERY_BUDGET_SECONDS`** = `300.0`


## Functions

### `verify_enrichment_task(request: Request) -> int`

OIDC for the enrichment queue's invoker; the audience is the enrichment handler (TaskEdge ``enrichment``).

### `consume(key: str, token: str, accepted: float | None = None, abandoned: threading.Event | None = None)`

One push delivery through the enrichment consumer; shared with the legacy sync-jobs handler.

``accepted`` is the handler's ``time.monotonic()`` before the executor hop. Only a retry or a slow
delivery logs its executor wait and run time (no ids). ``abandoned`` is set once the route answered its
budget 409. That retry met this delivery's lease and was consumed as BUSY, so a RETRY here re-arms the
row under a fresh wake instead of stranding it.

### `async run_enrichment_task(request: Request, _retry_count: int = Depends(verify_enrichment_task))`

`@router.post('/v2/enrichment/run', include_in_schema=False)`

### `maintain(now: float) -> dict[str, int]`

One maintenance pass: re-wake lost obligations, then admit overdue first-summary debt (C4).

Both halves are safe beside the legacy sequencer sweep: the outbox sweep is per-row CAS and the
summary-debt tick holds its own cursor lease, so a second owner never double-admits.

### `async sweep_enrichment(_retry_count: int = Depends(verify_enrichment_task))`

`@router.post('/v2/enrichment/sweep', include_in_schema=False)`

Cloud Scheduler ``enrichment-maintenance`` (*/2): 200 with counts; partial errors are counted, not 5xx.

## Internal functions

### `_delivery_budget() -> float`

### `_drain(work: asyncio.Future) -> None`

### `_audience() -> str`

### `_from_fresh_queue(request: Request) -> bool`

Cloud Tasks names the delivering queue; only fresh-queue deliveries pay the demotion read.

### `_task(payload: object) -> tuple[str, str] | None`
