# `database.phone_call_usage`

<small>`database/phone_call_usage.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/phone_call_usage.py)</small>

Phone call usage counters for free-tier quota enforcement.

Counters live in Redis (fail-open, auto-expiring) rather than Firestore because
the free-tier quota exists only to limit App-Review bypass and abuse; we never
need historical usage data. Keys roll over at month boundaries:

  Key:    phone_call_usage:{uid}:{YYYY-MM}
  Value:  integer call count (INCR)
  TTL:    ~40 days so the previous month expires naturally after rollover

If Redis is unavailable the read returns 0 (allow) and the increment silently
skips — same fail-open posture as the rest of ``database/redis_db.py``.

**`_TTL_SECONDS`** = `40 * 24 * 3600`


## Functions

### `get_current_month_count(uid: str) -> Tuple[int, int]`

Return (calls_initiated, reset_at_epoch) for the current monthly bucket.

### `reserve_current_month_slot(uid: str, monthly_limit: int) -> Tuple[bool, int, int]`

Atomically reserve one free-tier call slot.

Returns (reserved, used_before_reservation, reset_at_epoch). Redis failures
fail open to match the non-critical quota posture used by this module.

### `increment_current_month(uid: str) -> None`

`@try_catch_decorator`

Atomically bump the current month's call counter by 1.

## Internal functions

### `_period_id(now: datetime) -> str`

### `_period_reset_epoch(now: datetime) -> int`

Epoch seconds at which the current monthly bucket rolls over.

### `_key(uid: str, period_id: str) -> str`

### `_read_count(uid: str, period_id: str) -> int`

`@try_catch_decorator`
