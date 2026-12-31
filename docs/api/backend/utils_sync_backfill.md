# `utils.sync.backfill`

<small>`utils/sync/backfill.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/sync/backfill.py)</small>

Redis-backed legacy slot cleanup and daily spend guards for sync recovery.

**`_RELEASE_SLOT_SCRIPT`** = `"\nif redis.call('get', KEYS[1]) == ARGV[1] then\n    return redis.call('del', KEYS[1])\nend\nreturn 0\n"`

**`_RESERVE_SCRIPT`** = `"\nlocal existing = redis.call('get', KEYS[3])\nif existing then\n    return {1, tonumber(redis.call('get', KEYS[2]) or `


## class `BackfillReservation`

Decorators: `dataclass(frozen=True)`

- **`allowed`** = `bool`
- **`reason`** = `Optional[str]`
- **`retry_after`** = `Optional[int]`
- **`global_used_ms`** = `int`

## Functions

### `per_user_daily_limit_ms() -> int`

### `global_daily_limit_ms() -> int`

### `retry_after_next_utc_day() -> int`

### `release_backfill_slot(uid: str, job_id: str) -> None`

### `reserve_backfill_speech(uid: str, job_id: str, speech_ms: int) -> BackfillReservation`

## Internal functions

### `_key(key: str) -> str`

### `_admission_limits_enabled() -> bool`

### `_day_suffix() -> str`
