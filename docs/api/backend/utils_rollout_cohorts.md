# `utils.rollout_cohorts`

<small>`utils/rollout_cohorts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/rollout_cohorts.py)</small>

Bounded cohort cache and application wiring, shared by all serving hosts.

**`TTL_SECONDS`** = `60`

**`MAX_USERS`** = `4096`


## class `_Entry` *(internal)*

Decorators: `dataclass`

- **`future`** = `Future`
- **`expires`** = `float`

## class `_TTLReads` *(internal)*

Bounded positive/negative/error cache with one in-flight read per key.

### `__init__(self, reader: Callable[[str], Any], capacity: int = MAX_USERS, *, discovery: bool = False)`

### `request(self, key: str, *, background: bool) -> Future`

### `get(self, key: str) -> Any`

**Internal methods**

### `_refresh(self, key: str, entry: _Entry) -> None`

## Functions

### `configure_rollout_runtime() -> None`

## Internal functions

### `_submit_read(fn, *args)`

### `_dream_cohort_degraded(outcome: str) -> None`

### `_in_rollout_cohort(uid: str, name: str, *, legacy_members: tuple[str, ...] | None = None, legacy_all: bool = False) -> bool`

Warm checks cost zero reads; missing fields retain explicit legacy env members.

### `_load_rollout_cohorts(uid: str) -> None`

Preload in a synchronous request dependency (already on a worker thread).

### `async _warm_rollout_cohorts(uid: str) -> None`

Await the first listen read without blocking the loop or extending SDK retries.

### `_rollout_cohort_members(name: str) -> tuple[str, ...]`

Bounded background-job discovery; never query the collection per request.
