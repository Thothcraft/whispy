# `utils.held_content_cohort`

<small>`utils/held_content_cohort.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/held_content_cohort.py)</small>

Process-wide stale-while-refresh held-content cohort. Serving checks never wait on IO.

HELD_CONTENT_ENABLED is the kill switch and is read before the cache. A missing
snapshot denies. A confirmed-absent document falls back to HELD_CONTENT_COHORT.
Malformed documents and refresh failures never widen the last decision.

**`TTL_SECONDS`** = `60`

**`COHORT_ENV`** = `'HELD_CONTENT_COHORT'`


## class `_Snapshot` *(internal)*

Decorators: `dataclass`

- **`tokens`** = `str | None`
- **`seen`** = `bool`
- **`expires`** = `float`
- **`pending`** = `bool`
- **`malformed_logged`** = `bool`

## class `RuntimeCohort`

### `__init__(self, reader: Callable = read_held_content_cohort, *, clock: Callable = time.monotonic, submit = None)`

### `tokens(self) -> str`

**Internal methods**

### `_publish(self, raw: str, source: str) -> str`

### `_failure(self, reason: str) -> None`

### `_refresh(self, environment: str, snapshot: _Snapshot) -> None`

### `_schedule(self, environment: str, snapshot: _Snapshot) -> None`

## Functions

### `admitted(uid: str) -> bool`

Kill switch first. Cohort membership never admits a request the switch denies.

### `async refresh_held_content_cohort_forever() -> None`

Startup poller. Request checks share the TTL and the single in-flight read.
