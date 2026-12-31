# `utils.proactivity_flags`

<small>`utils/proactivity_flags.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/proactivity_flags.py)</small>

Server-side v2 flag authority shared by admission and exclusive mentor dispatch.

**`FLAG_TTL_SECONDS`** = `300`

**`ERROR_TTL_SECONDS`** = `60`

**`MAX_CACHE_ENTRIES`** = `4096`

**`FLAG_KEY`** = `'proactivity_v2'`


## class `_FlagResult` *(internal)*

Decorators: `dataclass(frozen=True)`

- **`expires_at`** = `float`
- **`enabled`** = `bool`
- **`error_type`** = `str`
- **`http_status`** = `int | None`

## class `ProactivityFlagUnavailable(ProactivityDenied)`

Content-free cached failure; never retain an SDK exception/response.

### `__init__(self, error_type: str, http_status: int | None)`

## Functions

### `flag_client() -> Any`

`@lru_cache(maxsize=1)`

### `flag_source() -> str`

``OMI_FLAGS_SOURCE``: ``posthog`` (default), ``dual`` (serve PostHog, compare Omi) or ``omi``.

### `enabled(uid: str) -> bool`

### `mentor_pipeline(uid: str) -> str | None`

Resolve the exclusive mentor lane for this user: 'v2' or no lane.

The legacy mentor pipeline was deleted after v2 reached 100%: every
non-'v2' answer (unflagged user, non-cohort host, mid-flight invalid flip)
means no mentor dispatch, never the removed path. Flag errors deny the
same way ``enabled`` does — ``ProactivityFlagUnavailable`` with the
rate-limited diagnostic — instead of falling back to a deleted lane.

## Internal functions

### `_log_flag_error(result: _FlagResult) -> None`

### `_error_result(exc: Exception, expires_at: float) -> _FlagResult`

### `_cached_result(uid: str) -> _FlagResult | None`

### `_compare_omi(uid: str, served: bool) -> None`

### `_posthog_enabled(uid: str) -> bool`

Cache true/false for 300s and failures for 60s, failing closed on errors.
