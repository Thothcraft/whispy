# `database.backlog_release_budget`

<small>`database/backlog_release_budget.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/backlog_release_budget.py)</small>

Atomic fleet budgets for automatic held-audio release. No fail-open fallback.

One UTC-day counter and one token bucket, shared by every worker. As with recovery
pacing, Redis TIME prevents clock skew from minting credit, missing state starts the
bucket empty, and an ambiguous reply can waste budget but never overspend it.

**`BUCKET_KEY`** = `'rl:backlog-release:v1:bucket'`

**`DAY_PREFIX`** = `'rl:backlog-release:v1:day:'`

**`BURST_SECONDS`** = `600`

**`LUA`** = `"\nlocal clock = redis.call('TIME')\nlocal now = tonumber(clock[1]) + tonumber(clock[2]) / 1000000\nlocal rate, per_day,`


## Functions

### `reserve(seconds: float, *, redis_client: Any = None) -> bool`

Spend fleet budget for this much audio. Any failure answers no: the audio stays held.
