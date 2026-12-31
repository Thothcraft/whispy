# `utils.stt.live_health`

<small>`utils/stt/live_health.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/live_health.py)</small>

Bounded fleet STT evidence; Redis faults leave the process-local route usable.

**`PROVIDERS`** = `frozenset({'modulate', 'soniox', 'deepgram', 'parakeet'})`

**`LANGUAGES`** = `MODULATE_SUPPORTED_LANGUAGES | frozenset().union(*PARAKEET_SUPPORTED_LANGUAGES_BY_MODEL.values())`

**`SCORE_BUCKET_SECONDS`** = `300`

**`SCORE_BUCKETS`** = `3`

**`REDIS_DEADLINE_SECONDS`** = `0.075`

**`CACHE_REFRESH_SECONDS`** = `5.0`

**`CACHE_STALE_SECONDS`** = `15.0`

**`INTEREST_STALE_SECONDS`** = `900.0`

**`LOCAL_PROBE_INTERVAL_SECONDS`** = `10.0`

**`LOCAL_EVENTS_CAP`** = `256`

**`LOCAL_KEYS_CAP`** = `256`

**`WRITE_IN_FLIGHT_LIMITS`** = `{'result': 8, 'bench': 4}`

**`BENCH_UPDATE`** = `"\nlocal endpoint = redis.call('GET', KEYS[1]) or ''\nlocal account = redis.call('GET', KEYS[2]) or ''\nlocal t = redis.`

**`BENCH_CLEANUP`** = `"\nlocal raw = redis.call('GET', KEYS[1])\nif (raw or '') ~= ARGV[1] then\n  return 0\nend\nlocal sep = raw:find(':', 1,`


## class `ProviderState`

Decorators: `dataclass(frozen=True)`

- **`score`** = `float`
- **`samples`** = `int`
- **`bench`** = `str | None`
- **`bench_until`** = `float`

### `excluded(self) -> bool`

`@property`

## class `FleetHealth(CostHealthMixin)`

### `__init__(self, *, clock: Callable[[], float] = time.time, redis_client: Any = None, probe_jitter: Callable[[str], float] | None = None) -> None`

### `record(self, provider: str, language: str | None, outcome: str, *, endpoint: str | None = None) -> None`

### `schedule(self, coroutine: Any, *, write_path: str, kind: str) -> None`

Best-effort result write; account/selection benches use the retry map.

### `quarantine(self, provider: str, kind: str, seconds: float, *, endpoint: str | None = None) -> None`

### `cached_snapshot(self, providers: list[str], language: str | None, *, endpoint: str | None = None) -> dict[str, ProviderState]`

Read only pod memory on connect; keep known benches when scores go stale.

### `has_fresh_fleet_snapshot(self) -> bool`

Whether cached routing state came from a recent successful fleet read.

### `async refresh_once(self) -> None`

One bounded Redis batch off the connection path, including probe leases.

### `async refresh_forever(self) -> None`

### `try_admit_recovery_probe(self, provider: str, *, endpoint: str | None = None) -> bool`

Consume a background fleet permit, or a jittered pod-local fallback.

**Internal methods**

### `_check_identity(self) -> str`

Reset in-memory views when stage/endpoint/credential identity changes.

### `_merge_bench(self, provider: str, retained: str) -> None`

Learn the strongest quarantine a shared bench update kept.

### `_redis(self) -> Any`

### `async _bounded(self, operation: Any) -> Any`

### `_score_keys(self, scope: str, language: str, bucket: int) -> tuple[str, str]`

### `_local_score(self, scope: str, language: str) -> ProviderState`

### `_combined_bench(self, scope: str, now: float) -> tuple[str, float]`

Strongest live deadline: an active family account bench dominates
this endpoint's selection bench; an expired one still reports.

### `async _write_result(self, provider: str, language: str, outcome: str, *, endpoint: str | None = None, expected_identity: str | None = None) -> None`

### `async _write_bench(self, bench_identity: str, kind: str, until: float, *, expected_identity: str | None = None) -> bool`

### `_account_bench_until(self, provider: str) -> float`

Keep a selection write from replacing an active account quarantine.

### `_bench_write_done(self, bench_identity: str, kind: str, until: float, identity: str, task: asyncio.Task[bool]) -> None`

### `_drain_pending_benches(self) -> None`

Start bounded Redis attempts without waiting on the connection path.

## Functions

### `bounded_language(language: str | None) -> str`

### `scoped_identity(provider: str, endpoint: str | None) -> str`

Opaque in-memory partition for one serving endpoint's selection state.

### `scope_family(identity: str) -> str`

## Internal functions

### `_selection_prefix(identity: str) -> str`

### `_selection_state_key(identity: str) -> str`

### `_selection_probe_key(identity: str) -> str`

### `_selection_score_keys(identity: str, language: str, bucket: int) -> tuple[str, str]`
