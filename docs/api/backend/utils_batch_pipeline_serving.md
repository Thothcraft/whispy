# `utils.batch_pipeline.serving`

<small>`utils/batch_pipeline/serving.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/serving.py)</small>

Serving-side lease API. Authentication is at the router; all IO is lazy.

**`HELD_PARTIAL_INTERVAL_SECONDS`** = `300`

**`HELD_PARTIAL_TICK_SECONDS`** = `20.0`

**`HELD_PARTIAL_READS_PER_HOUR`** = `120000`

**`HELD_PARTIAL_READS_PER_UNIT`** = `16`

**`HELD_PARTIAL_CHECKPOINT_READ_RESERVE`** = `2`

**`HELD_PARTIAL_WINDOW_SECONDS`** = `3600.0`

**`RELEASE_HELD_INTERVAL_SECONDS`** = `60.0`

**`HELD_PASS_COUNT_KEYS`** = `('pages', 'units', 'partial', 'waiting', 'error', 'reads')`


## class `Serving`

### `__init__(self, store, *, metrics = None, projector = None, cleanup = None, reap_staging = None, enrichment_sweep = None, recovery = None, leader = None, outbox = None)`

### `queue(self, pool = 'batch')`

### `pull(self, limit: int, capacity: PoolCapacity, *, pool: str = 'batch')`

### `complete(self, result: WorkResult, token: str) -> bool`

### `drain_owner(self, owner_id: str, *, recovered: str | None = None)`

Commit the owner's ready rows. ``recovered`` (a recovery wake) also
releases that unit and its content's ready siblings past the head wait
(the unit itself also past the catch-up depth hold).

### `async drain_settled_async(self, owner_id: str) -> None`

`@with_batch_privacy_attempt`

A provider unit of ``owner_id`` settled: commit the owner's ready rows and walk its chain.

The owner-only half of a recovery wake without a recovered unit, so no row skips the head
wait or the catch-up depth hold. Global maintenance stays with the periodic owner.

### `async reconcile_async(self, *, recover_quarantine = False, periodic = False, owner_id = None, recovered = None, owner_only = False)`

`@with_batch_privacy_attempt`

### `reconcile(self, *, recover_quarantine = False, periodic = False, owner_id = None, recovered = None, owner_only = False) -> list[str]`

Returns async follow-ups an owner-chain wake wants run first.

### `dispatch_recovery(self)`

Dispatch-loop tick: quarantine recovery only, on the maintenance leader.

### `refresh_fresh_guard(self) -> bool`

Use the maintenance lease, including outside the potentially slow pass.

**Internal methods**

### `_leads(self, periodic: bool) -> bool`

### `_reconcile_owner(self, owner_id: str, recovered: str | None) -> list[str]`

### `_charge_held_partial_reads(self, counts: dict) -> None`

### `_held_partial_page_budget(self) -> int`

Full pages this tick may still examine under the hourly read governor.

### `_log_held_partial_segment(self, counts: dict, segment_started: float, budget_pages: int) -> None`

One INFO line per sweep segment; a wrapped scan closes the pass with
one summed line. Counts and durations only, never an id.

### `_maintain(self, *, recover_quarantine: bool, recovery_caller = None)`

Idempotent, transaction-fenced maintenance: cleanup, sweeps, discovery, recovery, drain.

### `_drain_ready_page(self)`

## Functions

### `serving_for_stage(stage: str) -> Serving`

### `start_serving_from_env()`

Start projection consumers on the processes that own projection policy.

### `async stop_serving(runtime)`

## Internal functions

### `_serving_for_stage(stage: str) -> Serving`

`@lru_cache(maxsize=2)`

### `_metrics() -> QueueMetrics`

`@lru_cache(maxsize=1)`

### `async _supervise_backlog_heartbeat(stop)`

### `async _supervise_fresh_guard(stop)`
