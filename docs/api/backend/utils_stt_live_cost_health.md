# `utils.stt.live_cost_health`

<small>`utils/stt/live_cost_health.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/live_cost_health.py)</small>

Fleet-owned cost gate state. All I/O runs in bounded background tasks.

**`COST_CACHE_CAP`** = `4096`

**`CAS`** = `"\nlocal current = redis.call('GET', KEYS[1])\nif (current or '') ~= ARGV[1] then return 0 end\nlocal mode_keys = tonumb`

**`FAILOVER_SURGE_CENSOR_SECONDS`** = `90 * 60`

**`SOLE_PRIMARY_FAMILY`** = `'modulate'`

**`SOLE_PRIMARY_GUARD_FAMILY`** = `'soniox'`


## class `CostHealthUnavailable(RuntimeError)`

Expected missing cache during a Redis outage; selection uses static order.

### `__init__(self, message: str, *, states: dict[str, GateState] | None = None) -> None`

## class `_IdentityChanged(RuntimeError)` *(internal)*

An awaited write observed a different environment identity than queued.

## class `_RedisCallFailed(RuntimeError)` *(internal)*

A Redis operation itself failed, as distinct from post-commit bookkeeping.

## class `_CostStateContention(RuntimeError)` *(internal)*

The bounded CAS loop lost all retries without a Redis call failure.

## class `CostHealthMixin(ABC)`

- **`_clock`** = `Callable[[], float]`
- **`_lock`** = `ContextManager[Any]`
- **`_identity`** = `str`
- **`_redis_retry_at`** = `float`
- **`_cost_local`** = `dict[tuple[str, str], GateState]`
- **`_cost_cached`** = `dict[tuple[str, str], GateState]`
- **`_cost_interests`** = `dict[tuple[str, str], float]`
- **`_cost_preferred`** = `dict[tuple[str, str], float]`
- **`_cost_fresh`** = `dict[tuple[str, str], float]`
- **`_cost_unreconciled`** = `set[tuple[str, str]]`
- **`_cost_surge_until`** = `dict[str, float]`
- **`_cost_server_offset`** = `float`

### `schedule(self, coroutine: Any, *, write_path: str, kind: str) -> None`

`@abstractmethod`

### `init_cost_health(self) -> None`

### `cost_snapshot(self, targets: list[Target] | tuple[Target, ...], language: str) -> dict[str, GateState]`

### `cost_stage(self, target: str, language: str) -> int`

Conservative (global/language minimum) gate stage; no side effects.

### `prefer_recovery(self, target: str, language: str) -> None`

### `record_session(self, target: str, language: str, outcome: str, generations: dict[str, int] | None = None, uid: str | None = None, reason: str | None = None) -> bool`

### `quarantine_target(self, target: str, seconds: float) -> None`

### `cost_generations(self, target: str, language: str) -> dict[str, int]`

### `async refresh_cost_once(self) -> None`

**Internal methods**

### `_redis(self) -> Any`

`@abstractmethod`

### `async _bounded(self, operation: Any) -> Any`

`@abstractmethod`

### `_check_identity(self) -> str`

`@abstractmethod`

### `_account_bench_until(self, provider: str) -> float`

`@abstractmethod`

### `_init_cost_metrics(self, targets) -> None`

### `_publish_cost_state(target: str, state: GateState) -> None`

`@staticmethod`

### `_fleet_now(self) -> float`

### `async _server_now(self, expected_identity: str | None = None) -> float`

### `_cost_target(target_id: str) -> Target | None`

`@staticmethod`

### `_cost_is_fresh(self, key: tuple[str, str], now: float) -> bool`

### `_cost_view(self, key: tuple[str, str], fresh: bool) -> GateState`

### `_effective_stages(self, uid: str, language: str) -> dict[str, int]`

Gate stage of every registry target that could serve this user.

Mirrors configured eligibility and the per-request primary projection
in ``live_router.select``. Transient dial cooldowns remain local to the
router. Uses the conservative global/language view.

### `_open_failover_surge(self, benched: str, until: float | None = None) -> None`

Open the failover-surge window on every target that inherits the legs.

Benching a target mass-failovers its in-flight sessions onto the
remaining targets; their connect deaths in the window are censored
from burst evidence (2026-10-28 burst bench at a 1.0% rate).

### `_failover_surge_open(self, target: str, now: float) -> bool`

### `async _fresh_failover_surge(self, target: str, now: float, identity: str) -> tuple[bool, dict[str, str]]`

Probe the source deadlines that the target CAS must fence.

Snapshot cadence is not a censor boundary. The CAS validates these
exact values, and every rejected CAS retry probes again.

### `_sole_primary_blocked(self, target: str, stages: dict[str, int]) -> bool`

Held target may not become the only stage-100 share (2026-10-28).

### `async _write_cost_quarantine(self, target: str, update: Callable[[GateState], GateState], *, expected_identity: str | None = None) -> None`

### `_cost_event(self, target: str, language: str, old: GateState, new: GateState, failed: bool | None = None, *, local: bool = False) -> None`

### `async _cost_update(self, key: tuple[str, str], update: Callable[[GateState], GateState], failed: bool | None = None, *, expected_identity: str | None = None, on_commit: Callable[[], None] | None = None, on_identity_changed: Callable[[str], None] | None = None, hold_update: Callable[[GateState], GateState] | None = None, promotion_targets: tuple[str, ...] | None = None, surge_probe: Callable[[], Awaitable[dict[str, str]]] | None = None, serving_language: str | None = None) -> GateState`

### `async _write_cost_result(self, target: str, language: str, failed: bool, generations: dict[str, int] | None, witness: str, minimum_share: int = 5, *, connect: bool = False, expected_identity: str | None = None, promotion_targets: tuple[str, ...] | None = None) -> None`

## Functions

### `trial_minimum_share(uid: str, entry: Target) -> int`

Smallest trial stage whose re-entry cohort holds this user (100: none).

A vote is dropped while ``0 < stage < minimum_share``; 0 admits it at
every trial stage (used while the escape serves the user).
