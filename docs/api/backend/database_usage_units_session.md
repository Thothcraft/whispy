# `database.usage_units_session`

<small>`database/usage_units_session.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/usage_units_session.py)</small>

Bounded, session-owned month totals; only open UTC buckets refresh each minute.

## class `UsageUnitsSession`

One closed-bucket sum plus one open hour/day, never a cache per user/process.

Full scans reconcile late/backdated writes every 900 seconds. Rollover
closes the previous buckets with one final read before freezing their sums.
Failed reads leave the last successful cache intact for a bounded retry.

### `__init__(self)`

### `invalidate(self)`

### `read(self, uid, period, client, entitlements)`

## Internal functions

### `_add(left, right)`
