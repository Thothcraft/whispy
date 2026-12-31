# `utils.stt.window_replicas`

<small>`utils/stt/window_replicas.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/window_replicas.py)</small>

Process-local live-window GPU quarantine, never a family/fleet bench.

Only ready IPs supplied by the pressure poller may be selected. One failed pod
cannot exclude its siblings; every POST has a distinct bounded admission token
so an old completion cannot heal a newer failure. Discovery owns background work;
the HTTP seam below posts only the admitted audio and shares its queue budget.

## class `QueueTimeout(TimeoutError)`

Deadline expired while waiting for the listener's STT semaphore.

## class `PostAttempt`

Decorators: `dataclass`

- **`started`** = `bool`

### `cancelled(self, *, deadline_expired: bool) -> bool | None`

## class `_State` *(internal)*

Decorators: `dataclass`

- **`generation`** = `int`
- **`failures`** = `int`
- **`until`** = `float`
- **`probing`** = `bool`

## class `ReplicaAdmission`

Decorators: `dataclass(frozen=True)`

- **`ip`** = `str`
- **`state`** = `_State`
- **`generation`** = `int`

### `url(self, original: str) -> str`

## class `WindowReplicas`

- **`MAX_REPLICAS`** = `64`
- **`BASE_COOLDOWN_SECONDS`** = `120.0`
- **`MAX_COOLDOWN_SECONDS`** = `300.0`

### `__init__(self, *, clock: Callable[[], float] = time.monotonic) -> None`

### `claim(self, ready: tuple[str, ...], *, exclude: frozenset[str] = frozenset(), discovered: tuple[str, ...] | None = None) -> ReplicaAdmission | None`

### `has_candidate(self, ready: tuple[str, ...], *, exclude: frozenset[str]) -> bool`

### `attempt_budget(self, remaining: float, ready: tuple[str, ...], exclude: set[str], retry: bool) -> float`

### `service_available(self) -> bool`

Missing discovery may use the VIP only with some known closed pod.

No history is not an outage. Open/half-open pods keep their original
deadlines and probe ownership until fresh identities can name a probe.

### `settle(self, admission: ReplicaAdmission, *, failed: bool | None) -> None`

## Functions

### `parse_window_response(response: httpx.Response, duration: float, normalize: Callable[[RawSegment], RawSegment]) -> list[RawSegment]`

### `raise_if_non_replica_error(error: Exception, fail: Callable[..., None]) -> None`

Account/rate/input refusals cannot be retried on another GPU.

### `service_snapshot_allows(pressure: Any, circuit_state: str, replicas: WindowReplicas, *, attempted: bool = False) -> bool`

Use the admission owner's own fresh/grace math; never invent headroom.

### `async post_service_window(post: Callable[[bytes], Awaitable[httpx.Response]], fail: Callable[..., None], normalize: Callable[[RawSegment], RawSegment], pcm: bytes, duration: float) -> list[RawSegment]`

One VIP POST during admitted pressure grace; no unknown-pod quarantine.

### `can_route_replicas(api_url: str, family_url: str | None, ready: tuple[str, ...]) -> bool`

Only the default, internal HTTP family endpoint may use its pod pool.

### `async post_window(wav: bytes, *, url: str, budget: float, get_client: Callable[[], Any], get_semaphore: Callable[[], Any], attempt: PostAttempt | None = None) -> httpx.Response`

One HTTP attempt; semaphore time consumes the same advertised budget.
