# `utils.workers.consumer`

<small>`utils/workers/consumer.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/workers/consumer.py)</small>

Queue consumer protocol and the push/pull drivers (contract (a)).

The batch GPU worker keeps ``WorkerQueue`` unchanged; this protocol is for CPU kinds (enrichment,
provider STT) hosted on the ``workers`` role. Push deliveries are Cloud Tasks wakes named
``{prefix}-{row_id}-{wake_token}``; the outbox row is the only state.

Response mapping (contract (d)), via ``http_response``:
    DONE / DEFERRED / DISCARDED / STALE / BUSY -> 200 {"status": outcome, "reason": reason}
    RETRY                                       -> 409 retry.retry_response(reason)
An unexpected exception propagates (the route answers 500) and counts ``omi_consumer_unexpected_total``.

**`CONSUMER_UNEXPECTED_TOTAL`** = `Counter('omi_consumer_unexpected_total', 'Unexpected exceptions raised by queue consumers (the row stays leased; the swe`

**`CONSUMER_RESULTS_TOTAL`** = `Counter('omi_consumer_results_total', 'Queue consumer deliveries by outcome and reason.', ['kind', 'outcome', 'reason'])`

**`_LOST_LEASE`** = `Result(Outcome.STALE, ConsumerReason.STALE_TOKEN)`


## class `Role(StrEnum)`

Deployable role that hosts the consumer (B8 vocabulary).

- **`WORKERS`** = `'workers'`
- **`GPU_BATCH`** = `'gpu_batch'`

## class `Result`

Decorators: `dataclass(frozen=True)`

- **`outcome`** = `Outcome`
- **`reason`** = `ConsumerReason | RetryReason`
- **`available_at`** = `float | None`
- **`defer_cause`** = `str | None`

### `__post_init__(self) -> None`

## class `QueueConsumer(Protocol)`

- **`kind`** = `ClassVar[OutboxKind]`
- **`role`** = `ClassVar[Role]`
- **`lease_seconds`** = `ClassVar[float]`
- **`heartbeat_seconds`** = `ClassVar[float]`

### `process(self, claim: Claim, heartbeat: Callable[[], bool]) -> Result`

``heartbeat()`` renews lease_until; False means the lease was lost: stop and return STALE.

## Functions

### `run_push(consumer: QueueConsumer, outbox: Outbox, row_id: str, wake_token: str, *, now: float) -> Result`

Handle one Cloud Tasks wake: claim by key, process, settle the row.

### `async run_push_async(consumer, outbox: Outbox, row_id: str, wake_token: str, *, now: float, run_sync: Callable[..., Awaitable]) -> Result`

``run_push`` for a consumer with ``process_async``: identical claim, settle and counting.

Store work goes through ``run_sync`` (an executor); the consumer awaits its own IO on the loop,
so a long vendor answer holds no executor thread.

### `run_pull(consumer: QueueConsumer, outbox: Outbox, *, limit: int, now: float) -> list[Result]`

Claim up to ``limit`` due rows and process each; one consumer exception stops the batch.

### `http_response(result: Result) -> JSONResponse`

The only push mapping (contract (d)): 200 for consumed deliveries, 409 retry for RETRY.

## Internal functions

### `_settle(consumer: QueueConsumer, outbox: Outbox, claim: Claim, result: Result, now: float) -> Result`

Apply a consumer's result to the row. A fenced-out write means the lease was lost: STALE.

### `_process(consumer: QueueConsumer, outbox: Outbox, claim: Claim, now: float) -> Result`

### `_count(consumer: QueueConsumer, result: Result) -> Result`

### `_unclaimed(consumer: QueueConsumer, claimed: object) -> Result`
