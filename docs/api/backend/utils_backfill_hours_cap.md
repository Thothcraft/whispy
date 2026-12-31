# `utils.backfill_hours_cap`

<small>`utils/backfill_hours_cap.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/backfill_hours_cap.py)</small>

Default-off per-user-day backfill/import transcribed-hours cap for ``unlimited_v2``.

The cap counts exactly what the finops meter attributes to a user-day: the
``transcription_seconds`` recorded on ``users/{uid}/hourly_usage`` documents for
the current UTC day (the same basis ``stt_usage_daily.csv`` and
``unit_cost_user_day.tx_sec`` use). Nothing here estimates: an unreadable meter
admits transcription instead of inventing a refusal.

The cap is deliberately narrower than the meter. It only refuses admissions the
caller marks as **backfill/import** work (the sync ``backfill`` lane and the
batch ``backfill`` lane). Live listen and fresh sync/batch capture never pass
that marker, so live capture is untouched even on a user-day already above the
cap. The meter itself cannot separate backfill seconds from live seconds; the
admission lane is the separation, and it is exact for the work being admitted.

Two runtime settings, both read at the admission boundary:

* ``UNLIMITED_V2_BACKFILL_HOURS_CAP_ENABLED`` (bool, default ``false``) — the
  kill switch. ``false`` bypasses every read below and restores current behavior.
* ``UNLIMITED_V2_BACKFILL_HOURS_CAP_HOURS`` (hours, default ``24``) — the daily
  cap level. A blank, unparseable or non-positive value keeps the default level;
  the boolean above is the only on/off authority.

Only the current ``unlimited_v2`` plan is in scope. Every other plan — Free,
Plus, and the deprecated paid tiers — resolves unchanged in both modes; those
plans already have a finite allowance that bounds a backfill day.

**`ENABLED_ENV`** = `'UNLIMITED_V2_BACKFILL_HOURS_CAP_ENABLED'`

**`HOURS_ENV`** = `'UNLIMITED_V2_BACKFILL_HOURS_CAP_HOURS'`

**`DEFAULT_CAP_HOURS`** = `24.0`

**`REASON`** = `'unlimited_v2_backfill_day_tx_hours_cap'`

**`CAP_PLAN`** = `PlanType.unlimited_v2`

**`BACKFILL_PLANES`** = `frozenset({'sync', 'batch'})`

**`_EXEMPT_REASONS`** = `frozenset({'marketplace_reviewer', 'release_probe', 'byok'})`

**`_TRUTHY`** = `frozenset({'1', 'true', 'yes', 'on'})`

**`_READ_TTL_SECONDS`** = `30.0`

**`_READ_CACHE_LIMIT`** = `4096`

**`BLOCKS`** = `Counter('omi_unlimited_v2_backfill_day_cap_blocks_total', 'Backfill/import admissions refused by the default-off unlimit`


## Functions

### `cap_enabled() -> bool`

Read the kill switch at the call boundary; absent means off.

### `cap_hours() -> float`

The configured daily cap level in hours; invalid values keep the default.

### `cap_seconds() -> float`

### `is_cap_plan(plan: Any) -> bool`

True only for the current ``unlimited_v2`` plan; unknown values are not capped.

### `transcribed_seconds_for_day(uid: str, day: date, *, firestore_client: Any = None) -> int`

Sum ``transcription_seconds`` over one user-day's hourly documents.

Raises on an unreadable store; callers decide whether that admits or refuses.

### `exhausted(uid: str, *, now: Optional[datetime] = None, firestore_client: Any = None) -> bool`

True when this user-day already reached the cap for an ``unlimited_v2`` account.

Fails open (admits) on any unreadable dependency: a missing meter is never
evidence that the cap was reached.

### `refuse(uid: str, allowance: TranscriptionAllowance, *, plane: str = 'sync', now: Optional[datetime] = None) -> TranscriptionAllowance`

Close a managed backfill allowance when the plan's user-day is at the cap.

A capped user-day is answered exactly like the plan running out of managed
minutes: ``on_device`` with zero remaining, so every existing caller (held
offline segments, HTTP 402) keeps its own contract. Live planes are never
closed here, whatever the caller passes.

### `defers_upload(uid: str, allowance: TranscriptionAllowance, *, now: Optional[datetime] = None) -> bool`

The one enforcement point: a backfill upload over the day cap is deferred, not held.

Sync upload admission answers it with a retryable ``backfill_capacity`` before any
audio is consumed, so the client keeps the recording and retries after the UTC day
rolls. Sync segments and batch units never consult the cap, so no server hold is
ever created for it.

### `refuses(uid: str, *, plane: str = 'sync', now: Optional[datetime] = None) -> bool`

Whether this backfill admission is refused by the cap, recording the surface.

## Internal functions

### `_utc_day(now: datetime) -> date`

### `_field_filter(field_path: str, operator: str, value: Any) -> Any`

### `_cached_seconds_today(uid: str, day: date, *, now_monotonic: float, firestore_client: Any = None) -> int`

### `_prune_read_cache(day: date) -> None`

### `_plan_for(uid: str) -> Any`
