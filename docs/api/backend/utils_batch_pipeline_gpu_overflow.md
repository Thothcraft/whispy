# `utils.batch_pipeline.gpu_overflow`

<small>`utils/batch_pipeline/gpu_overflow.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/gpu_overflow.py)</small>

Is the GPU ring past a priority's backlog SLO? The capacity input to overflow at admission.

``saturated(store, priority=Priority.FRESH)`` answers from a per-priority process cache and never
blocks: a stale entry schedules one background read on the rollout executor (as ``utils.rollout.runtime_percent`` does) and the call
returns the last answer. Each read takes two numbers for that priority: the enqueue time of the
oldest admissible ready unit (``oldest_admissible_ready``: never allowance holds or deferred retries)
and the admissible ready count (``ready_for_capacity``, the HPA's own signal). Saturation starts when
the age reaches the enter threshold with at least ``min_ready_units`` waiting, and stops once the
age falls below the exit threshold or fewer than half that many units wait. The count gate keeps a
few stuck heads (old age, idle ring) from reading as a backlog.

Every failure answers "not saturated": the unit stays on GPU and waits, which is today's routing,
with its audio in custody. A cold process answers "not saturated" until its first read lands.
Callers apply their own kill switch (vendor overflow, legacy capacity fallback).

**`REFRESH_SECONDS`** = `30.0`


## class `GpuOverflow`

### `__init__(self, sample: Sample, *, priority: int = Priority.FRESH, clock: Callable[[], float] = time.time, monotonic: Callable[[], float] = time.monotonic, submit: Callable[[Callable[[], None]], Any] | None = None) -> None`

### `saturated(self) -> bool`

**Internal methods**

### `_start_refresh(self) -> None`

### `_refresh(self) -> None`

### `_settle(self, active: bool, age: float) -> None`

## Functions

### `saturated(store: Any, priority: int = Priority.FRESH) -> bool`

The process's answer for a priority (store bound once per priority).

Unknown priorities and stores without the reads never saturate. At most three samplers exist.

## Internal functions

### `_submit(fn: Callable[[], None]) -> Any`

### `_priority_sample(oldest: _Oldest, count: _Count, priority: int) -> Sample`
