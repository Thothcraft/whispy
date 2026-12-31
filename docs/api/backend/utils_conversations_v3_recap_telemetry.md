# `utils.conversations.v3.recap_telemetry`

<small>`utils/conversations/v3/recap_telemetry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/v3/recap_telemetry.py)</small>

Join beta recap dispatch and cache outcomes to existing gateway accounting receipts.

**`_WINDOW_SECONDS`** = `300`

**`_TRIGGERS`** = `frozenset({'first_open', 'retry', 'timed_refresh'})`

**`_BOOL`** = `{'true': True, 'false': False}`


## class `RecapObservation`

Decorators: `dataclass(frozen=True)`

- **`_viewer_key`** = `bytes | None`
- **`request`** = `str | None`
- **`interval`** = `str | None`
- **`trigger`** = `str | None`
- **`foreground`** = `bool | None`
- **`speech_eligible`** = `bool | None`

### `record(self, outcome: str, *, gateway_request: str | None = None) -> None`

## Functions

### `observe(uid: str, headers: Headers) -> RecapObservation`

### `scoped(uid: str, observation: RecapObservation | None)`

`@contextmanager`

### `admit_dispatch() -> RecapObservation | None`

### `active() -> bool`

## Internal functions

### `_header(headers: Headers, name: str) -> str | None`

### `_uuid(value: str | None) -> str | None`

### `_digest(key: bytes, value: str) -> str`
