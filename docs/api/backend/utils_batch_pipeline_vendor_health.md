# `utils.batch_pipeline.vendor_health`

<small>`utils/batch_pipeline/vendor_health.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/vendor_health.py)</small>

Cross-pod batch vendor health (slice C): breaker, day-keyed audio caps, Soniox budget latch, runway.

Implements ``vendor_route_contracts.VendorHealth``. Slice B asks ``allows(service)`` before choosing
a vendor route; slice D calls ``reserve`` inside the intent mint and ``record_attempt`` when an
attempt settles. Nothing in production calls this module until those slices wire it, so merging
it changes no routing.

State lives in Redis so every pod sees the same breaker and the same daily usage:

* per-minute outcome buckets (``vh:v1:<service>:m:<minute>``) feed the ops section 1.4 signals:
  call-error rate, funds refusals, rate limits, validated-empty rate and the latency tail;
* one breaker record per vendor (closed or open, reason, opened_at, consecutive probe successes),
  updated with optimistic transactions;
* one fleet-wide half-open probe token per vendor (``SET NX PX``);
* day, month, hour and lifetime audio-second counters, reserved atomically in Lua at intent mint.

``allows`` never touches the network: it answers from a snapshot refreshed in the background every
``refresh_seconds``. A missing or stale snapshot falls back to this pod's process-local copy of
the same state (every write goes to both); only if that fails too does a vendor answer
``STATE_UNAVAILABLE``. A cap or budget reached is ``(False, DAILY_CAP_REACHED |
MONTHLY_BUDGET_REACHED)``: unhealthy, never an error. ``gpu`` is always healthy.

Modulate has no balance API, so runway comes from our own usage: an operator enters the balance
read after a top-up (``runway`` in ``BATCH_VENDOR_HEALTH_THRESHOLDS``), and runway is that balance
minus our metered spend since it was entered, over the trailing-24h spend rate. The spend since
entry is measured from this module's first observation of the entry, so it slightly undercounts
when the entry is made before any pod refreshes.

**`COUNT_FIELDS`** = `('n', 'ok', 'err', 'funds', 'rate', 'empty', 'timed', 'slow_degraded', 'slow_open')`

**`FAILURE_FIELDS`** = `frozenset({'err', 'funds', 'rate'})`

**`RUNWAY_MAX_HOURS`** = `24.0 * 365`

**`BUCKET_TTL_SECONDS`** = `2 * 3600`

**`BREAKER_TTL_SECONDS`** = `86400`

**`DAY_TTL_SECONDS`** = `3 * 86400`

**`MONTH_TTL_SECONDS`** = `40 * 86400`

**`HOUR_TTL_SECONDS`** = `26 * 3600`

**`REDIS_TIMEOUT_SECONDS`** = `0.5`

**`SPEND_RATE`** = `Gauge('omi_batch_pipeline_vendor_spend_usd_per_hour', 'Trailing-24h batch vendor spend rate from our own metered usage',`

**`RUNWAY_HOURS`** = `Gauge('omi_batch_pipeline_vendor_runway_hours', 'Operator-entered vendor balance minus our metered spend since, over the`

**`_RESERVE_LUA`** = `"\nlocal cost = tonumber(ARGV[1])\nlocal day_cap, month_cap = tonumber(ARGV[2]), tonumber(ARGV[3])\nlocal day = tonumber`


## class `Counts`

Decorators: `dataclass(frozen=True)`

- **`n`** = `int`
- **`ok`** = `int`
- **`err`** = `int`
- **`funds`** = `int`
- **`rate`** = `int`
- **`empty`** = `int`
- **`timed`** = `int`
- **`slow_degraded`** = `int`
- **`slow_open`** = `int`

## class `BreakerRecord`

The latched part of the breaker. Degraded is never latched: it is read from the windows.

Decorators: `dataclass(frozen=True)`

- **`state`** = `str`
- **`reason`** = `VendorHealthReason`
- **`opened_at`** = `float`
- **`successes`** = `int`

### `to_raw(self) -> dict[str, str]`

### `from_raw(cls, raw: Mapping[Any, Any]) -> 'BreakerRecord'`

`@classmethod`

## class `Usage`

Decorators: `dataclass(frozen=True)`

- **`day_seconds`** = `float`
- **`month_seconds`** = `float`
- **`last24h_seconds`** = `float`
- **`total_seconds`** = `float`

## class `HealthStore(Protocol)`

### `record(self, service: str, fields: Mapping[str, int], now: float) -> None`

### `buckets(self, service: str, now: float, seconds: float) -> dict[int, dict[str, int]]`

### `update_breaker(self, service: str, step: Callable[[BreakerRecord], BreakerRecord]) -> BreakerRecord`

### `try_probe(self, service: str, now: float, interval: float) -> bool`

### `reserve(self, service: str, seconds: float, now: float, day_cap: float | None, month_cap: float | None) -> int`

### `usage(self, service: str, now: float) -> Usage`

### `anchor(self, service: str, as_of: float) -> float`

## class `MemoryStore`

Process-local twin of ``RedisStore``: the fallback state and the test double.

### `__init__(self) -> None`

### `record(self, service: str, fields: Mapping[str, int], now: float) -> None`

### `buckets(self, service: str, now: float, seconds: float) -> dict[int, dict[str, int]]`

### `update_breaker(self, service: str, step: Callable[[BreakerRecord], BreakerRecord]) -> BreakerRecord`

### `try_probe(self, service: str, now: float, interval: float) -> bool`

### `reserve(self, service: str, seconds: float, now: float, day_cap: float | None, month_cap: float | None) -> int`

### `usage(self, service: str, now: float) -> Usage`

### `anchor(self, service: str, as_of: float) -> float`

## class `RedisStore`

Shared state. Every method may raise; ``VendorHealthService`` catches and falls back.

- **`PREFIX`** = `'vh:v1'`

### `__init__(self, client: Any) -> None`

### `record(self, service: str, fields: Mapping[str, int], now: float) -> None`

### `buckets(self, service: str, now: float, seconds: float) -> dict[int, dict[str, int]]`

### `update_breaker(self, service: str, step: Callable[[BreakerRecord], BreakerRecord]) -> BreakerRecord`

### `try_probe(self, service: str, now: float, interval: float) -> bool`

### `reserve(self, service: str, seconds: float, now: float, day_cap: float | None, month_cap: float | None) -> int`

### `usage(self, service: str, now: float) -> Usage`

### `anchor(self, service: str, as_of: float) -> float`

**Internal methods**

### `_key(self, service: str, suffix: str) -> str`

## class `View`

Decorators: `dataclass(frozen=True)`

- **`at`** = `float`
- **`state`** = `str`
- **`reason`** = `VendorHealthReason`
- **`probe_eligible`** = `bool`
- **`usage`** = `Usage`

## class `VendorHealthService`

``VendorHealth`` for the batch provider route. One per process (``get_vendor_health``).

``routes`` returns the active route table's route configs (slice B injects its ladder); caps,
budgets and prices come from there. ``shared`` is the cross-pod store, or None for local only.

### `__init__(self, *, shared: HealthStore | None, local: HealthStore | None = None, routes: Callable[[], Mapping[str, contracts.RouteConfig]] = _builtin_routes, settings: Callable[[], config.HealthSettings] = config.settings, enabled: Callable[[], bool] = config.health_enabled, clock: Callable[[], float] = time.time, rng: Callable[[], float] = random.random, background: bool = True) -> None`

### `allows(self, service: str) -> tuple[bool, VendorHealthReason]`

### `peek(self, service: str) -> tuple[bool, VendorHealthReason]`

``allows`` that never takes the fleet's half-open probe: an open breaker is unhealthy.

For callers that only choose where a unit waits or starts (admission selection, a held
unit's early redrive). The probe belongs to the caller about to mint a vendor call
(``ProviderSttStage._healthy``); a probe taken anywhere else is spent without a call, and
the breaker, which closes only on probe successes, stays open after the vendor recovers.

### `reserve(self, service: str, audio_seconds: float) -> tuple[bool, VendorHealthReason]`

Count ``audio_seconds`` against today's cap and the month budget, atomically across pods.

Called inside the intent mint. No refund: an unbilled refusal still spent the reservation,
which can only make the cap conservative. Never raises.

### `record_attempt(self, service: str, outcome: VendorAttemptOutcome, *, latency_seconds: float | None = None) -> None`

Feed one settled attempt's outcome into the breaker windows. Never raises.

### `refresh(self) -> None`

Refresh every vendor's shared snapshot and the health gauges. Never raises.

**Internal methods**

### `_allows(self, service: str, *, take_probe: bool = True) -> tuple[bool, VendorHealthReason]`

### `_refresh_one(self, service: str, t: config.Thresholds, now: float) -> None`

### `_evaluate(self, store: HealthStore, service: str, t: config.Thresholds, now: float) -> View`

### `_current_view(self, service: str, t: config.Thresholds) -> tuple[View, Callable[[], bool]]`

### `_probe_live(self, service: str, now: float) -> bool`

Caller holds ``_lock``. True while a won token is unspent and inside its interval.

### `_take_probe(self, service: str) -> bool`

### `_maybe_refresh(self, now: float, t: config.Thresholds) -> None`

### `_caps(self, service: str) -> tuple[float | None, float | None]`

(day cap seconds, month budget seconds); a budget without a price fails closed at zero.

### `_cap_reason(self, service: str, usage: Usage) -> VendorHealthReason | None`

### `_export(self, service: str, settings: config.HealthSettings, now: float) -> None`

## Functions

### `increments(outcome: VendorAttemptOutcome, latency_seconds: float | None, t: config.Thresholds) -> dict[str, int] | None`

Bucket fields one settled attempt adds, or None when the outcome is not a health signal.

### `window(buckets: Buckets, now: float, seconds: float) -> Counts`

Sum of the whole-minute buckets inside the trailing window (current minute included).

### `assess(buckets: Buckets, now: float, t: config.Thresholds) -> tuple[str, VendorHealthReason]`

The trip signal the windows show now: OPEN, DEGRADED or CLOSED, with the reason.

### `advance(record: BreakerRecord, buckets: Buckets, now: float, t: config.Thresholds, event: str | None = None) -> BreakerRecord`

Next breaker record after ``event`` (a bucket field just recorded) or a plain refresh.

Closed opens on any OPEN signal. Open re-arms its window on every failure (a failed half-open
probe waits another full window), counts consecutive successes, and closes once enough probes
succeeded, no OPEN signal remains and the close window's failure rate is under the bound.

### `get_vendor_health(routes: Callable[[], Mapping[str, contracts.RouteConfig]] | None = None) -> VendorHealthService`

The process's service. Redis client creation failure leaves it process-local only.

## Internal functions

### `_provider(value: object) -> str`

Closed provider label (reason-label ratchet CLOSED_HELPERS): VENDOR_SERVICES else 'unknown'.

### `_rate(part: int, whole: int) -> float`

### `_day(now: float) -> int`

### `_month(now: float) -> str`

### `_hours(now: float) -> range`

### `_text(value: Any) -> str`

### `_over(used: float, cost: float, cap: float | None) -> bool`

### `_builtin_routes() -> Mapping[str, contracts.RouteConfig]`

### `_admitted(service: str) -> bool`

### `_legacy_view(service: str) -> tuple[bool, VendorHealthReason]`

Kill-switch answer: today's process-local Modulate guard; nothing gates other vendors.
