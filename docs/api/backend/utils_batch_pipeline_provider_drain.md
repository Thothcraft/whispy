# `utils.batch_pipeline.provider_drain`

<small>`utils/batch_pipeline/provider_drain.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/provider_drain.py)</small>

Coalesced owner merge wakes for settled provider-STT units.

A provider unit settles in its own delivery, outside the GPU pump, so nothing told the ordered
merge that the owner had a ready row: only the 100-row maintenance page found it, and two owners
could fill that page (2026-11-13). This is the provider route's equivalent of the pump's
drain-after-publication.

One task per owner per process. Every request that arrives while the task lives folds into it:
a burst of settles for one owner costs two drains, not one per unit. Each round drains once after
``delay`` (strict order, fresh-first) and once more after the merge's head wait, when rows that
were ready behind an unready head become committable. A request during a round schedules exactly
one further round.

Past ``max_owners`` live tasks a request is not dropped: the owner waits in arrival order and
starts when a task ends, so an owner's only settle still gets its drain.

The wake is a hint held in memory. A lost task (instance stop) delays that owner until its next
settle or the maintenance page, as before this module existed; the job rows stay the only state.

**`DRAIN_DELAY_SECONDS`** = `2.0`

**`HEAD_WAIT_MARGIN_SECONDS`** = `2.0`

**`MAX_OWNERS`** = `4096`

**`TASK_NAME`** = `'provider_owner_drain'`

**`DRAIN_CONCURRENCY`** = `4`


## class `OwnerDrainCoalescer`

### `__init__(self, drain: Callable[[str], Awaitable[None]], *, head_wait: Callable[[], float], delay: float = DRAIN_DELAY_SECONDS, max_owners: int = MAX_OWNERS, concurrency: int = DRAIN_CONCURRENCY, sleep: Callable[[float], Awaitable[None]] = asyncio.sleep)`

### `pending(self) -> int`

### `request(self, owner_id: str) -> bool`

Ask for one drain of ``owner_id``. Must be called on the event loop. Returns False
when the owner had to queue behind the task bound (it still drains, later).

**Internal methods**

### `_start(self, owner_id: str) -> None`

### `async _once(self, owner_id: str) -> None`

### `async _run(self, owner_id: str) -> None`
