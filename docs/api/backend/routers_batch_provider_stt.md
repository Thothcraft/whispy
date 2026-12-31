# `routers.batch_provider_stt`

<small>`routers/batch_provider_stt.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/batch_provider_stt.py)</small>

Batch provider-STT route ``POST /v2/batch-pipeline/provider-stt/run`` (contracts (a), (d)).

A Cloud Tasks wake ``pst-{row_id}-{wake_token}`` for one ``provider_stt`` outbox row. The row is the only state.
Responses follow contract (d): 200 for every consumed delivery, 409 ``retry`` for expected retries, 400 for a
malformed task, 500 only for an unexpected exception. Never 429 or 503.

Mounted once in ``main.py`` by lane 1 after #22388's ``main.py`` edit reaches integration.

**`ROUTE`** = `'/v2/batch-pipeline/provider-stt/run'`

**`_BOUNDED_ID`** = `128`


## Functions

### `verify_provider_stt_task(request: Request) -> int`

### `run_delivery(row_id: str, wake_token: str, *, consumer: ProviderSttConsumer | None = None, outbox: Outbox | None = None) -> Result`

### `wake_owner_merge(owner_id: str) -> None`

The settled-unit hook: one coalesced ordered-merge drain for the owner (kill-switched).

### `async run_delivery_async(row_id: str, wake_token: str, *, consumer: ProviderSttConsumer | None = None, outbox: Outbox | None = None) -> Result`

The serving delivery: store/GCS/VAD work on the sync executor, the vendor call awaited on the
event loop (Velma batch is synchronous-only, so its open request must not hold a thread).

### `async run_provider_stt(request: Request, _retry_count: int = Depends(verify_provider_stt_task))`

`@router.post(ROUTE, include_in_schema=False)`

## Internal functions

### `_bounded(value: object) -> bool`

### `_malformed() -> JSONResponse`

### `async _run_sync(fn, *args, **kwargs)`

### `async _drain_owner(owner_id: str) -> None`
