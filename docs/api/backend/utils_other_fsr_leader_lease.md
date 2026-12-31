# `utils.other.fsr_leader_lease`

<small>`utils/other/fsr_leader_lease.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/fsr_leader_lease.py)</small>

Best-effort fleet maintenance admission; Redis outages fail open.

Production coordination defaults on independently of read-optimization cohorts.
FSR_MAINTENANCE_COORDINATION_ENABLED=false restores per-replica execution.

The opaque owner token fences renew/release, and a monotonically increasing
generation identifies each ownership epoch. A separate tick key limits recovery
scans to one admission per interval. Once it expires, even a heartbeating owner
cannot block takeover. Queue sampling ties cooldown to a live owner so a dead
publisher cannot delay alert-visible takeover. Callbacks are admitted
only after revalidating ownership; cooperative scan boundaries can call
``check_leader_lease``. This is not a replacement for transactional job claims:
already-issued external operations cannot be revoked by a Redis lease.

**`T`** = `TypeVar('T')`

**`_LEASE_TOTAL`** = `Counter('omi_fsr_leader_lease_total', 'Fleet maintenance lease admissions.', ['loop', 'outcome'])`

**`QUEUE_AGE_LOOP`** = `'publish_all_queue_oldest_ready_ages'`

**`_ADMIT`** = `"\n-- fsr_admit\nlocal owner = redis.call('GET', KEYS[1])\nlocal generation = 0\nlocal tick_ttl = redis.call('PTTL', KEY`

**`_RENEW`** = `"\n-- fsr_renew\nif redis.call('GET', KEYS[1]) == ARGV[1] then\n    return redis.call('PEXPIRE', KEYS[1], ARGV[2])\nend\`

**`_RELEASE`** = `"\n-- fsr_release\nif redis.call('GET', KEYS[1]) == ARGV[1] then\n    if ARGV[2] == '1' then\n        redis.call('DEL', `

**`_LOOPS`** = `('reconcile_pending_deletion_wipes', 'reconcile_listen_finalization_jobs', 'reconcile_stale_processing_conversations', '`


## class `LeaseLost(RuntimeError)`

The admission's ownership epoch is no longer current.

## class `_Permit` *(internal)*

### `__init__(self, lease: LeaderLease, token: str, generation: int, ttl_ms: int, started: float)`

### `begin_admission(self, started: float, max_hold: float) -> None`

### `heartbeat_delay(self) -> float`

### `end_admission(self) -> None`

### `check(self, *, require_ownership: bool = False) -> None`

**Internal methods**

### `_hold_expired(self, now: float) -> bool`

### `_check(self, *, require_ownership: bool) -> None`

## class `LeaderLease`

One process's ownership state for one fleet loop (also a hermetic test seam).

### `__init__(self, loop: str, *, redis_client: Any = None, clock: Callable[[], float] = time.monotonic)`

### `client(self) -> Any`

`@property`

### `run(self, callback: Callable[[], T], interval_seconds: float, *, on_skip: Callable[[], None] | None = None) -> T | None`

### `release(self, *, clear_tick: bool = False) -> None`

**Internal methods**

### `_stop_idle_heartbeat(self) -> None`

### `_keep_queue_owner_alive(self, permit: _Permit, on_skip: Callable[[], None] | None) -> None`

### `_release_token(self, *, clear_tick: bool = False) -> None`

## Functions

### `singleton_loops_enabled() -> bool`

### `queue_age_publisher_eligible() -> bool`

### `queue_age_lease_seconds() -> int`

### `check_leader_lease(*, require_ownership: bool = False) -> None`

Fence a boundary; publication requires confirmation after an admitted scan.

No permit means the lever is off or acquisition failed open, preserving
local work when Redis was already down before admission.

### `loop_lease(loop: str) -> LeaderLease`

`@lru_cache(maxsize=16)`

### `poll_delay(interval_seconds: float, *, deletion: bool = False, queue_age: bool = False) -> float`

Wake at an observed lease expiry rather than overshooting by a full tick.

The tick key enforces scan spacing for a live queue owner and for all
recovery loops. Queue ownership expires independently of the scan interval;
its own scheduler also polls before any expiry has been observed.

### `release_loop_leases(*, clear_tick: bool = False) -> None`

### `release_loop_leases_on_sigterm(signum: int, frame: Any) -> None`

Start bounded-client cleanup outside asyncio and the busy DB executor.

Never perform Redis work in a Python signal handler: it can interrupt a
thread while that same thread owns a Redis/permit lock.

### `install_loop_lease_sigterm_handler() -> None`

Chain the server's SIGTERM handler; preserve normal graceful shutdown.

## Internal functions

### `_redis_client() -> Any`

`@lru_cache(maxsize=1)`

### `_count(loop: str, outcome: str) -> None`

### `_ttl_ms(interval_seconds: float) -> int`

### `_max_hold_seconds(interval_seconds: float) -> float`
