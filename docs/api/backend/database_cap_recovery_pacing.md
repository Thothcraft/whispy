# `database.cap_recovery_pacing`

<small>`database/cap_recovery_pacing.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/cap_recovery_pacing.py)</small>

Atomic cross-pod audio + intent token buckets. No fail-open fallback.

Redis Lua is also used by redis_db's cross-pod request limiters. This dedicated
bounded client deliberately does not inherit their callers' fail-open policy.
The single, versioned key is shared by API and sync workers and by all owners.

**`KEY`** = `'rl:cap-hold-recovery:v1:global'`

**`LUA`** = `"\nlocal clock = redis.call('TIME')\nlocal now = tonumber(clock[1]) + tonumber(clock[2]) / 1000000\nlocal audio_rate, ho`


## class `Decision`

Decorators: `dataclass(frozen=True)`

- **`outcome`** = `str`
- **`retry_after`** = `float`
- **`reason`** = `str`

## Functions

### `reserve(seconds: float, *, redis_client: Any = None) -> Decision`

Spend both budgets before each *new* provider intent, including retries.

No refund: an ambiguous reply/write can waste capacity but never cause a
burst. A cached provider result is settled without calling this function.
