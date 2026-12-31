# `utils.stt.language_policy`

<small>`utils/stt/language_policy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/language_policy.py)</small>

Session-scoped live STT language prior and bounded output observations.

**`MIN_LETTERS`** = `24`

**`MIN_PROBABILITY`** = `0.95`

**`MAX_PENDING_DETECTIONS`** = `32`

**`MAX_DETECTION_CHARS`** = `512`

**`LIVE_PROVIDERS`** = `frozenset({'soniox', 'modulate', 'deepgram', 'parakeet'})`

**`MIN_LEARNED_SESSIONS`** = `3`

**`MAX_SONIOX_LANGUAGE_HINTS`** = `3`


## class `LiveLanguageProfile`

Decorators: `dataclass(frozen=True)`

- **`primary`** = `str`
- **`expected`** = `tuple[str, ...]`
- **`primary_group`** = `str`
- **`arm`** = `str`
- **`multi`** = `bool`
- **`in_scope`** = `bool`
- **`source`** = `str`

### `learning_enabled(self) -> bool`

`@property`

### `create(cls, language: str | None, *, multi: bool, uid: str | None, in_scope: bool = True, learned_sessions: list[dict[str, int]] | None = None) -> LiveLanguageProfile`

`@classmethod`

## class `LiveLanguageObservations`

Decorators: `dataclass`

- **`profile`** = `LiveLanguageProfile`
- **`providers`** = `set[str]`
- **`constraints`** = `set[str]`
- **`counts`** = `Counter[str]`
- **`out_codes`** = `Counter[str]`
- **`language_counts`** = `Counter[str]`
- **`pending`** = `set[asyncio.Task[Any]]`
- **`telemetry_failure_logged`** = `bool`
- **`learning_scheduled`** = `bool`

### `warn_once(self) -> None`

### `connected(self, provider: str, language: str) -> None`

### `observe(self, segment: dict[str, Any], provider: str, spawn: Any) -> None`

### `async summarize(self, uid: str | None = None) -> None`

**Internal methods**

### `_record(self, provider: str, result: tuple[str, str | None]) -> None`

### `async _persist(self, uid: str, counts: dict[str, int]) -> None`

## Functions

### `learned_expected(primary: str, sessions: list[dict[str, int]]) -> tuple[str, ...]`

### `prefer_hintable_soniox(profile: LiveLanguageProfile | None, models: Collection[str], exclude: Collection[str], circuit_ready: Callable[[], bool], preferred_service: str | None = None) -> bool`

Read-only admission; the actual connect still owns its breaker probe.

### `soniox_hints(language: str, profile: LiveLanguageProfile | None = None) -> list[str]`

### `connection_constraint(provider: str, language: str, profile: LiveLanguageProfile) -> str`

### `classify_output(text: str, profile: LiveLanguageProfile, provider_language: str | None = None) -> tuple[str, str | None]`

Classify one finalized segment; caller runs uncertain detection off-loop.

### `observe_live_segments(host: Any, segments: list[dict[str, Any]], provider: str) -> None`

### `record_live_connection(host: Any, provider: str) -> None`
