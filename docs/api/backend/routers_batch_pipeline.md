# `routers.batch_pipeline`

<small>`routers/batch_pipeline.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/batch_pipeline.py)</small>

Private OIDC batch worker RPC. Rollback closes intake, never accepted leases.

**`ENRICHMENT_RETRIES`** = `Counter('batch_enrichment_sync_reprocess_retries_total', 'Enrichment task retries by expected or unexpected class', ['re`

**`EXPECTED_RETRIES`** = `{('utils.enrichment.outbox', 'FirstSummaryCallbackPending'): 'callback_pending', ('utils.enrichment.admission', 'SyncCon`


## class `WorkerRequest(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`stage`** = `Literal['prod', 'dev']`

### `service(self)`

## class `PullRequest(WorkerRequest)`

- **`limit`** = `int`
- **`pool`** = `Literal['batch', 'live']`
- **`capacity`** = `PoolCapacity`

## class `LeaseToken(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`segment_id`** = `str`
- **`token`** = `str`

## class `HeartbeatRequest(WorkerRequest)`

- **`leases`** = `list[LeaseToken]`

## class `CompleteRequest(WorkerRequest)`

- **`result`** = `WorkResult`
- **`token`** = `str`

## class `FailRequest(WorkerRequest)`

- **`segment_id`** = `str`
- **`token`** = `str`

## class `RedriveRequest(WorkerRequest)`

- **`segment_id`** = `str`

## class `IdleRequest(WorkerRequest)`

- **`gpu_id`** = `str`
- **`token`** = `str`

## class `ShadowProjectionRequest(WorkerRequest)`

- **`segment_id`** = `str`
- **`payload`** = `dict`

## Functions

### `expected_retry_reason(error: BaseException) -> str | None`

### `dependency_failure(error: BaseException) -> bool`

Conversation processing's HTTP contract for a failed dependency (LLM/provider step or app), not a bug.

``process_conversation`` raises 429 (BYOK rate limit or quota), 500 (generic processing failure) or
502 (selected app failed). Inside a task delivery these are transient dependency outages: answering
500 would make Cloud Tasks system-throttle the queue (contract (d)). Other 4xx stay unexpected.

### `verify_worker(request: Request) -> int`

### `async pull(body: PullRequest)`

`@router.post('/pull', include_in_schema=False)`

### `async heartbeat(body: HeartbeatRequest)`

`@router.post('/heartbeat', include_in_schema=False)`

### `async complete(body: CompleteRequest)`

`@router.post('/complete', include_in_schema=False)`

### `async fail(body: FailRequest)`

`@router.post('/fail', include_in_schema=False)`

### `async recover_quarantine(body: RedriveRequest, request: Request)`

`@router.post('/recover-quarantine', include_in_schema=False)`

Keep paid STT inside an active request across ordinary revision draining.

Retried/duplicate tasks can reconcile the original intent; start() never
authorizes a second provider invocation. The payload carries no owner ID.

### `async redrive_dead(body: RedriveRequest)`

`@router.post('/redrive-dead', include_in_schema=False)`

### `async requeue_quarantined(body: RedriveRequest)`

`@router.post('/requeue-quarantined', include_in_schema=False)`

Same private worker OIDC boundary; usable even with expiry disabled.

### `async requeue_record(body: RedriveRequest)`

`@router.post('/requeue-record', include_in_schema=False)`

Private worker OIDC; rechecks the record reason and commit privacy fence.

### `async shadow_recover(body: RedriveRequest)`

`@router.post('/shadow-recover', include_in_schema=False)`

### `async shadow_project(body: ShadowProjectionRequest)`

`@router.post('/shadow-project', include_in_schema=False)`

### `async gpu_idle(body: IdleRequest)`

`@router.post('/gpu-idle', include_in_schema=False)`

### `async reconcile(body: WorkerRequest)`

`@router.post('/reconcile', include_in_schema=False)`

### `async metrics()`

`@router.get('/metrics', include_in_schema=False)`

### `async authorize_compute(body: HeartbeatRequest, request: Request)`

`@router.post('/authorize-compute', include_in_schema=False)`

### `async enrichment_response(payload: dict)`
