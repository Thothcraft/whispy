# `database.import_quotas`

<small>`database/import_quotas.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/import_quotas.py)</small>

Rolling transcript import budgets, shared by every worker for a user.

**`IMPORT_QUOTA_WINDOW_SECONDS`** = `30 * 24 * 60 * 60`

**`_IMPORT_QUOTA_DEFAULTS`** = `{'upload': 100, 'byte': 1024 * 1024 * 1024}`

**`_RESERVE_IMPORT_QUOTA_LUA`** = `"\nlocal clock = redis.call('TIME')\nlocal now = tonumber(clock[1]) + tonumber(clock[2]) / 1000000\nlocal window = tonum`

**`_RELEASE_IMPORT_QUOTA_LUA`** = `"\nlocal amount = tonumber(redis.call('HGET', KEYS[2], ARGV[1]) or '0')\nif redis.call('ZREM', KEYS[1], ARGV[1]) == 1 th`


## Functions

### `import_quota_limit(kind: str) -> int`

The configured limit; uploads and bytes have the same allowance on every plan.

### `reserve_import_quota(uid: str, kind: str, amount: int) -> Optional[str]`

Reserve an upload or bytes in the last 30 days; None when the budget is spent.

Redis errors propagate: imports must not store unmetered transcripts.
Byte reservations are released unless conversation creation succeeds.
Upload reservations are released when the request does not start an import.

### `release_import_quota(uid: str, kind: str, reservation: str) -> None`

Drop a reservation that should not count; safe to repeat.

## Internal functions

### `_quota_keys(uid: str, kind: str) -> tuple[str, str]`
