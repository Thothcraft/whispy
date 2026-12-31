# `utils.pusher_record_finish`

<small>`utils/pusher_record_finish.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/pusher_record_finish.py)</small>

Bounded process ownership of closed sockets' durable projection drains.

**`MAX_CLOSED_RECORD_DRAINS`** = `closed_record_drain_cap()`

**`MAX_ABANDON_RECORD_DRAINS`** = `abandon_record_drain_cap()`

**`PREPARED_ABANDON_DEADLINE_SECONDS`** = `30.0`

**`MAX_QUEUED_ABANDON_RECORD_DRAINS`** = `256`

**`ABANDON_QUEUE_DEADLINE_SECONDS`** = `60.0`


## class `_AbandonEntry` *(internal)*

Decorators: `dataclass`

- **`worker`** = `asyncio.Task`
- **`barrier`** = `Any`
- **`futures`** = `Any`
- **`prepared`** = `set[str] | None`
- **`expiry`** = `asyncio.TimerHandle | None`
- **`revision`** = `int`

## class `ProjectionQueueWaitTimeout(TimeoutError)`

Capacity expired; the committed slot still belongs to the drain worker.

## class `RecordProjectionQueue(asyncio.Queue[AudioProjection])`

Track queued work per conversation without inspecting Queue internals.

### `__init__(self, maxsize: int)`

### `stage_committed(self, item: AudioProjection) -> None`

### `promote_pending(self) -> None`

### `async deliver_pending(self, *, timeout: float | None) -> None`

### `put_nowait(self, item: AudioProjection) -> None`

### `get_nowait(self) -> AudioProjection`

### `has_conversation(self, cid: str) -> bool`

## Functions

### `closed_record_drain_cap() -> int`

### `log_closed_record_drain_cap() -> None`

`@lru_cache(maxsize=1)`

### `abandon_evicted_record_drain(task, barrier, futures, *, prepared: set[str] | None = None) -> bool`

One owner per ended worker; bounded FIFO overflow keeps producer fences.

### `retain_closed_record_drain(task: asyncio.Task, *, on_capacity: Callable[[], object] | None = None) -> bool`

Transfer an existing worker, never restart or certify its unfinished work.

At capacity the caller retains ownership and cancels as before. The optional
abandonment coordinator attests stoppage only after executor settlement;
immutable receipts and the token remain for repair's tail proof. Shutdown cancels
the tracked owner and its worker; process death is still the repair proof.
Only a closed outcome enum is logged, never exception text or task names.

## Internal functions

### `_start_abandon(entry)`
