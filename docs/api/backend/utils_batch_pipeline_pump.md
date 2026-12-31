# `utils.batch_pipeline.pump`

<small>`utils/batch_pipeline/pump.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/pump.py)</small>

Supervised dedicated GPU loop. Admission rollback never stops durable draining.

**`SEGMENT_OWNER_MEMO`** = `4096`

**`HEARTBEAT_TIMEOUT_SECONDS`** = `8`

**`ADMISSION_LEASES_PER_CALL`** = `4`

**`ADMISSION_CALL_TIMEOUT_SECONDS`** = `10`


## class `Pump`

### `__init__(self, scheduler: Scheduler, worker: BatchWorker, *, merge: OrderedMerge | None = None, metrics: QueueMetrics | None = None, batch_size: int = 8, poll_seconds: float = 2, on_committed: Callable[[dict], Any] | None = None, capacity: Callable[[], PoolCapacity] | None = None, project_pending: Callable[[], Any] | None = None, authorize_compute: Callable[[list[LeasedWork]], dict] | None = None, publish_concurrency: int | None = None, leader: LeaderLease | None = None, inline_metrics: bool = True, flights: int = 1, shadow = None, timings: StageTimings | None = None)`

### `async run(self, stop_event: asyncio.Event) -> None`

SIGTERM sets stop_event; in-flight chains drain with heartbeats intact.

### `async run_once(self, *, stop_event: asyncio.Event | None = None, maintain: bool = True, borrow_when_fresh_busy: bool = False) -> int`

### `async sample_metrics(self) -> None`

One complete queue-age sample; failures keep the last values and freshness.

### `async drain_owner(self, owner_id: str) -> None`

**Internal methods**

### `async _maintain_loop(self, stop_event: asyncio.Event) -> None`

### `async _lane(self, stop_event: asyncio.Event, *, maintain: bool = True, borrow_when_fresh_busy: bool = False) -> None`

### `async _renew(self, leases: list[LeasedWork], done: asyncio.Event, lost: set[str]) -> None`

### `async _run_blocking(self, stage, executor, function, *args, **kwargs)`

### `async _maintain(self) -> None`

### `_authorize_call(self, leases: list[LeasedWork]) -> dict`

One fail-closed HTTP leaf; serialize shared owners across all flights.

### `_merge_admission(parts: list[dict]) -> dict`

`@staticmethod`

### `_authorize_in_calls(self, leases: list[LeasedWork]) -> dict`

Serial capped calls for the synchronous provider dispatch re-check.

### `async _authorize_flight_timed(self, leases: list[LeasedWork]) -> dict`

### `async _authorize_flight(self, leases: list[LeasedWork]) -> dict`

Pack first-seen owners; run only owner-disjoint calls together.

Orchestration stays on the event loop, with at most four HTTP leaves
in the dedicated pool. The number of calls and serial timeout bound
remain ceil(leases / cap), including a single owner's large flight.

### `_log_held_retry(scope: str, error: Exception) -> None`

`@staticmethod`

### `async _flight(self, stop_event: asyncio.Event | None, *, borrow_when_fresh_busy: bool = False) -> int`

`@with_batch_privacy_attempt`

### `async _release(self, leases: list[LeasedWork]) -> None`

### `async _owner_serial(self, owner_id: str)`

`@contextlib.asynccontextmanager`

Per-owner mutual exclusion; the entry lives only while someone holds or waits.

### `async _bounded_map(self, function, values) -> list`

Run ``function`` over ``values`` with at most publish_concurrency in flight.

### `async _drain_ready_owners(self, ready: list[str]) -> None`

Maintenance: discover owners with result_ready work, drain each once.

### `_remember_owner(self, segment_id: str, owner_id: str) -> None`

Bounded segment -> owner memo. A segment's owner is immutable after
admission, so a stale entry can only cause a harmless fenced drain probe.

### `async _publish(self, lease: LeasedWork, result_map: dict, lost: set[str]) -> bool`

One fenced transition. True only when the owner's ordered merge may advance.

### `async _drain_after_publication(self, owner_id: str) -> None`

### `async _publish_flight(self, leases: list[LeasedWork], result_map: dict, lost: set[str]) -> None`

Publish one flight's results.

Each transition stays an independent lease-fenced transaction. Owners
publish concurrently (bounded); an owner's transitions all land before
its single ordered drain, which the per-owner lock serializes with every
other drain this pump runs. ``publish_concurrency == 1`` is the legacy
serial path: lease order, one drain after each accepted transition.

## Internal functions

### `async _drain_task(task)`

Repeated caller cancellation cannot orphan a non-preemptible IO leaf.
