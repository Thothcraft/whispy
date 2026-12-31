# `utils.stt_cap_cohort`

<small>`utils/stt_cap_cohort.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt_cap_cohort.py)</small>

Process-wide stale-while-refresh token cohort; serving checks never wait for IO.

**`TTL_SECONDS`** = `60`


## class `_Snapshot` *(internal)*

Decorators: `dataclass`

- **`tokens`** = `str | None`
- **`expires`** = `float`
- **`pending`** = `bool`
- **`malformed_logged`** = `bool`

## class `RuntimeCohort`

### `__init__(self, reader: Callable = read_stt_cap_cohort, *, clock: Callable = time.monotonic, submit = None)`

### `tokens(self) -> str`

**Internal methods**

### `_observe(self, tokens: str | None) -> str`

### `_failure(self, reason: str) -> None`

### `_refresh(self, environment: str, snapshot: _Snapshot) -> None`

## Functions

### `async refresh_stt_cap_cohort_forever() -> None`

Startup-owned poller; demand checks share the same TTL and in-flight slot.
