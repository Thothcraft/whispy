# `utils.sync.cap_hold_redrive`

<small>`utils/sync/cap_hold_redrive.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/cap_hold_redrive.py)</small>

Scheduler-owned awaited redrive; persisted choice and worker leases own work.

**`LEGACY_CHOICES_PAGE`** = `5`

**`CHOICES_PAGE_CEILING`** = `8`

**`OWNER_ITEMS_CEILING`** = `10`

**`FLEET_SNAPSHOT_MAX_AGE_SECONDS`** = `300.0`

**`FLEET_SNAPSHOT_INTERVAL_SECONDS`** = `120.0`

**`FLEET_SNAPSHOT_WAIT_CEILING`** = `300.0`


## class `_SnapshotGate(TypedDict)` *(internal)*

- **`inflight`** = `bool`
- **`attempt_at`** = `float | None`

## Functions

### `enabled() -> bool`

### `parallel_drain_enabled() -> bool`

Bounded multi-owner drain is on unless switched off; off restores 5x1.

### `choices_page() -> int`

Processing owners visited per sweep, bounded below the shared sync pool.

### `owner_items() -> int`

Candidates one owner runs per rotation turn. Turns keep owners fair:
every visited owner advances the same number of items before any peer
gets another turn.

### `fleet_snapshot_enabled() -> bool`

### `fleet_snapshot_interval() -> float`

### `fleet_snapshot_wait() -> float`

### `owner(snap: Any, collection: str) -> str | None`

### `async sweep() -> dict`

## Internal functions

### `_env_number(raw_value: str | None, default: float, *, low: float, high: float) -> float`

### `async _paid_only(choices: list[Any]) -> list[Any]`

Keep this bounded page's choices whose owner is on an active paid plan, without writes.

The collection-group cursor still advances fairly across pages. Free,
missing and unreadable subscriptions are dropped (fail closed); the worker
rereads the entitlement before it spends anything.

### `async _run_fleet_snapshot() -> None`

### `_schedule_fleet_snapshot() -> asyncio.Task[Any] | None`

Start the gauge aggregation beside the sweep, never ahead of its work.

### `async _settle_fleet_snapshot(task: asyncio.Task[Any] | None) -> None`

Publish before the sweep returns when the aggregation fits its wait.
