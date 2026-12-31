# `utils.stt.batch_pressure`

<small>`utils/stt/batch_pressure.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/batch_pressure.py)</small>

Cached, bounded fleet pressure for window admission; no I/O on admission.

## class `ReplicaPressure`

Decorators: `dataclass(frozen=True)`

- **`pending`** = `int`
- **`oldest`** = `float`
- **`observed_at`** = `float`

## class `BatchPressure`

Bounded last-good observations; freshness and admission age are separate.

- **`REFRESH_SECONDS`** = `5.0`
- **`STALE_SECONDS`** = `15.0`
- **`REQUEST_TIMEOUT_SECONDS`** = `3.0`
- **`HTTP_OPERATION_TIMEOUT_SECONDS`** = `2.0`
- **`MAX_SNAPSHOT_AGE_SECONDS`** = `60.0`
- **`RESET_AFTER_FAILURES`** = `3`
- **`MAX_REPLICAS`** = `64`
- **`MAX_LIVE_PENDING_PER_REPLICA`** = `4`
- **`MAX_LIVE_OLDEST_SECONDS`** = `0.75`
- **`BUSY_REPLICA_SHARE`** = `0.5`

### `__init__(self) -> None`

### `start_from_env(self) -> None`

### `start(self, pool_host: str, min_replicas: int) -> None`

### `async stop(self) -> None`

### `allows(self, pool_host: str, min_replicas: int) -> bool`

### `ready_replicas(self) -> tuple[str, ...]`

Fresh, DNS-ready identities for live-window direct pod routing.

### `discovered_replicas(self) -> tuple[str, ...]`

Fresh DNS membership, independent of individual pressure samples.

**Internal methods**

### `_reset(self) -> None`

### `async _refresh_forever(self, pool_host: str, min_replicas: int) -> None`

### `_unavailable(self) -> None`

### `_fresh(self, now: float, max_age: float = STALE_SECONDS) -> dict[str, ReplicaPressure]`

### `_publish_counts(self, now: float) -> None`

### `_reason(self, min_replicas: int, now: float, *, max_age: float = STALE_SECONDS) -> str | None`

### `_read_thresholds(self) -> None`

### `async _fetch(self, ip: str, client: httpx.AsyncClient) -> ReplicaPressure`

### `async _refresh(self, pool_host: str, min_replicas: int, client: httpx.AsyncClient) -> bool`
