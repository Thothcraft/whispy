# `utils.batch_pipeline.projection_drain_diagnostics`

<small>`utils/batch_pipeline/projection_drain_diagnostics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/projection_drain_diagnostics.py)</small>

Bounded, identity-free admission aggregates. Never used for scheduling.

Origins survive both request coalescing boundaries as a bitmask. Launch triggers
are exclusive; origin masks are not exclusive sources. Timings are wall time,
including overlapping work, never CPU or billed cost. No IO except summary logs.

**`MAX_OWNERS`** = `1024`

**`MAX_CELLS`** = `256`

**`INTERVAL_SECONDS`** = `60`

**`ORIGINS`** = `{'unknown': 1, 'discovery_after_assignment': 2, 'predecessor_replay': 4, 'targeted_wake': 8, 'internal_retry': 16}`

**`TRIGGERS`** = `frozenset({'external', 'continuation', 'again', 'retry', 'unknown'})`

**`STOPS`** = `frozenset({'end', 'turn_deadline', 'yield', 'claim_busy', 'claim_held', 'privacy_unchanged', 'privacy_blocked', 'blocked`

**`TIMINGS`** = `('admission', 'executor_wait', 'claim_check', 'claim_acquire', 'prefetch_wait')`

**`BUCKETS_MS`** = `(1, 10, 100, 1000, 10000)`


## class `Turn`

Decorators: `dataclass`

- **`trigger`** = `str`
- **`origins`** = `int`
- **`started`** = `float`
- **`advanced`** = `int`
- **`steps`** = `int`
- **`stop`** = `str`
- **`executed`** = `bool`
- **`timings`** = `dict`

### `elapsed(self, name, seconds)`

## class `Diagnostics`

### `__init__(self)`

### `request(self, owner, mask, disposition)`

### `queue(self, owner, trigger, mask = 0, *, external_wake = False)`

### `requeue(self, owner, trigger)`

### `begin(self, owner)`

### `finish(self, owner, stop = None, *, cancelled = False, failed = False, flush = True)`

### `flush(self)`

### `close(self)`

## Functions

### `origin_mask(reason: str) -> int`

### `observe(name, fn, *args, **kwargs)`

Observe an existing synchronous call only in an instrumented admission.

### `worker_call(queued, fn, *args, **kwargs)`
