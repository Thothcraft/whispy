# `utils.fair_use`

<small>`utils/fair_use.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/fair_use.py)</small>

Fair-use engine for Omi.

Tracks per-user rolling speech hours via Redis minute buckets,
detects soft-cap violations, triggers LLM classification,
and manages graduated enforcement (warning → throttle → restrict).

**`FAIR_USE_ENABLED`** = `os.getenv('FAIR_USE_ENABLED', 'false').lower() == 'true'`

**`FAIR_USE_KILL_SWITCH`** = `os.getenv('FAIR_USE_KILL_SWITCH', 'false').lower() == 'true'`

**`FAIR_USE_THROTTLE_DECAY_ENABLED`** = `os.getenv('FAIR_USE_THROTTLE_DECAY_ENABLED', 'true').lower() not in ('false', 'off', '0')`

**`FAIR_USE_STAGE_QUIET_PERIOD`** = `timedelta(days=7)`

**`_METERED_FAIR_USE_DEFAULTS`** = `FAIR_USE_PROFILE_LIMITS['metered_transcription']['speech_milliseconds']`

**`FAIR_USE_DAILY_SPEECH_MS`** = `int(os.getenv('FAIR_USE_DAILY_SPEECH_MS', str(_METERED_FAIR_USE_DEFAULTS['rolling_day'])))`

**`FAIR_USE_3DAY_SPEECH_MS`** = `int(os.getenv('FAIR_USE_3DAY_SPEECH_MS', str(_METERED_FAIR_USE_DEFAULTS['rolling_three_days'])))`

**`FAIR_USE_WEEKLY_SPEECH_MS`** = `int(os.getenv('FAIR_USE_WEEKLY_SPEECH_MS', str(_METERED_FAIR_USE_DEFAULTS['rolling_week'])))`

**`_UNLIMITED_FAIR_USE_DEFAULTS`** = `FAIR_USE_PROFILE_LIMITS['unlimited_transcription']['speech_milliseconds']`

**`FAIR_USE_DAILY_SPEECH_MS_UNLIMITED`** = `int(os.getenv('FAIR_USE_DAILY_SPEECH_MS_UNLIMITED', str(_UNLIMITED_FAIR_USE_DEFAULTS['rolling_day'])))`

**`FAIR_USE_3DAY_SPEECH_MS_UNLIMITED`** = `int(os.getenv('FAIR_USE_3DAY_SPEECH_MS_UNLIMITED', str(_UNLIMITED_FAIR_USE_DEFAULTS['rolling_three_days'])))`

**`FAIR_USE_WEEKLY_SPEECH_MS_UNLIMITED`** = `int(os.getenv('FAIR_USE_WEEKLY_SPEECH_MS_UNLIMITED', str(_UNLIMITED_FAIR_USE_DEFAULTS['rolling_week'])))`

**`FAIR_USE_BUCKET_SECONDS`** = `int(os.getenv('FAIR_USE_BUCKET_SECONDS', '60'))`

**`FAIR_USE_REDIS_RETENTION_SECONDS`** = `int(os.getenv('FAIR_USE_REDIS_RETENTION_SECONDS', '691200'))`

**`FAIR_USE_CLASSIFIER_MISUSE_THRESHOLD`** = `float(os.getenv('FAIR_USE_CLASSIFIER_ABUSE_SCORE_THRESHOLD', '0.7'))`

**`FAIR_USE_CLASSIFIER_COOLDOWN_SECONDS`** = `int(os.getenv('FAIR_USE_CLASSIFIER_COOLDOWN_SECONDS', '43200'))`

**`FAIR_USE_EXEMPT_UIDS`** = `set(filter(None, os.getenv('FAIR_USE_EXEMPT_UIDS', '').split(',')))`

**`FAIR_USE_CHECK_INTERVAL_SECONDS`** = `int(os.getenv('FAIR_USE_CHECK_INTERVAL_SECONDS', '300'))`

**`FAIR_USE_RESTRICT_DAILY_DG_MS`** = `int(os.getenv('FAIR_USE_RESTRICT_DAILY_DG_MS', '1800000'))`

**`MAX_DAILY_AUDIO_HOURS`** = `int(os.getenv('MAX_DAILY_AUDIO_HOURS', '30'))`

**`MAX_DAILY_AUDIO_MS`** = `MAX_DAILY_AUDIO_HOURS * 3600 * 1000`

**`LIVE_SPEECH_SOURCES`** = `('realtime', 'sync_fresh')`

**`_VALID_SPEECH_SOURCES`** = `frozenset((*LIVE_SPEECH_SOURCES, 'sync_backfill', 'custom_stt'))`

**`_RELEASE_LOCK_SCRIPT`** = `'\nif redis.call("get", KEYS[1]) == ARGV[1] then\n    return redis.call("del", KEYS[1])\nelse\n    return 0\nend\n'`

**`_RECORD_SPEECH_ONCE_SCRIPT`** = `"\nlocal admitted = redis.call('set', KEYS[1], '1', 'EX', ARGV[4], 'NX')\nif admitted then\n    redis.call('hincrby', KE`

**`_RECORD_COUNTER_ONCE_SCRIPT`** = `"\nif redis.call('set', KEYS[1], '1', 'EX', ARGV[2], 'NX') then\n    redis.call('incrby', KEYS[2], ARGV[1])\n    redis.c`


## Functions

### `record_speech_ms(uid: str, speech_ms: int, source: str = 'realtime', idempotency_key: Optional[str] = None, raise_on_error: bool = False) -> None`

Record speech milliseconds into the current minute bucket.

Uses a Redis sorted set where:
  - member = Unix minute timestamp (as string)
  - score = Unix minute timestamp (for range queries)
The speech_ms is stored in a separate hash keyed by minute.
Source is part of the Redis key. Live enforcement reads only realtime and
sync_fresh; sync_backfill is deliberately isolated from live hard caps.

### `get_rolling_speech_ms(uid: str, sources: Optional[tuple[str, ...]] = None) -> Dict[str, Any]`

Get speech totals for rolling windows: daily (24h), 3-day (72h), weekly (168h).

Returns dict with keys: daily_ms, three_day_ms, weekly_ms.

### `get_rolling_backfill_speech_ms(uid: str) -> Dict[str, Any]`

Return historical recovery usage without including it in live enforcement.

### `fair_use_caps_for_plan(plan: Optional[PlanType | str] = None) -> tuple[int, int, int]`

Return the (daily_ms, three_day_ms, weekly_ms) soft-cap triggers for a plan.

Unlimited-tier plans get the raised triggers; everyone else gets the default tier.
plan=None yields the default tier (backwards-compatible for callers without plan context).

### `fair_use_caps_for_user(uid: str) -> tuple[int, int, int]`

Return the existing plan's fair-use caps without creating a subscription.

### `is_daily_audio_ceiling_exceeded(uid: str, speech_totals: Optional[Dict[str, Any]] = None) -> bool`

Hard anti-abuse ceiling on total daily audio, applied to ALL plans.

Reuses the live rolling daily meter (realtime + sync_fresh). Returns False when the
feature is disabled (MAX_DAILY_AUDIO_MS <= 0), fair-use is off, or the kill switch is on.
Exempt UIDs bypass the ceiling.

### `check_soft_caps(uid: str, speech_totals: Optional[Dict[str, Any]] = None, plan: Optional[PlanType] = None) -> List[Dict[str, Any]]`

Check if user exceeds any rolling speech cap.

Args:
    uid: User ID.
    speech_totals: Optional precomputed result from get_rolling_speech_ms().
        If None, fetches fresh from Redis.
    plan: Optional plan; selects the per-tier trigger thresholds. Unlimited-tier plans
        get raised triggers. plan=None uses the default tier (backwards-compatible).

Returns list of triggered caps, e.g.:
  [{'trigger': 'daily', 'speech_ms': 7500000, 'threshold_ms': 7200000}]

### `get_enforcement_stage(uid: str) -> str`

Get current enforcement stage from Firestore (cached in Redis for hot path).

### `invalidate_enforcement_cache(uid: str) -> None`

Clear cached enforcement state after an update.

### `is_free_credits_exhausted(uid: str) -> bool`

Check if a user is on a free (basic) plan with exhausted transcription credits.

Returns True only for non-paid users who have used all monthly credits.
Paid users and users with remaining credits return False.

### `escalate_enforcement(uid: str, triggered_caps: List[Dict[str, Any]], classifier_result: Optional[Dict[str, Any]] = None) -> Dict[str, Any]`

Escalate enforcement based on violations and classifier result.

Used for both abuse detection (LLM classifier) and free-exhausted users (#6083).
Free-exhausted users get a synthetic score > 0.7 instead of LLM classification,
so they follow the same graduated escalation: none → warning → throttle → restrict.

Returns dict describing the action taken.

### `clear_fair_use_on_upgrade(uid: str) -> bool`

Clear free-tier-derived fair-use enforcement when a user upgrades to a paid plan.

Only clears enforcement that originated from free-tier credit exhaustion
(last_classifier_type == 'free_exhausted'). Abuse-derived enforcement is preserved.

Returns True if enforcement was cleared, False otherwise.

### `normalize_expired_restriction_state(uid: str, state: Dict[str, Any], *, now: datetime | None = None) -> Dict[str, Any]`

Return effective state, persisting at most one expiry transition per read.

The kill switch preserves the original restrict-only behavior. New decay
writes compare the complete row transactionally so concurrent escalation or
quiet-period renewal cannot be overwritten by an old read.

### `get_hard_restriction_status(uid: str) -> tuple[bool, int | None]`

Return whether the user is hard-restricted and, when known, the retry window in seconds.

### `is_hard_restricted(uid: str) -> bool`

Check if a user is hard-restricted (speech cap enforced as hard block).

### `get_hard_restriction_retry_after_seconds(uid: str) -> int | None`

Return seconds until the active hard restriction expires, if known.

### `record_dg_usage_ms(uid: str, ms: int, idempotency_key: Optional[str] = None, raise_on_error: bool = False) -> None`

Atomically increment today's DG usage counter.

### `get_dg_budget_status(uid: str) -> Dict[str, Any]`

Get the DG budget status for a user.

Returns dict with: daily_limit_ms, used_ms, remaining_ms, exhausted, resets_at.

### `is_dg_budget_exhausted(uid: str) -> bool`

Fast check: is the user's daily DG budget used up?

Returns False on Redis errors (fail-open).

### `async trigger_classifier_if_needed(uid: str, triggered_caps: List[Dict[str, Any]], session_id: str = '') -> None`

Check if we should run the LLM classifier and handle enforcement.

Uses a Redis lock to prevent concurrent runs for the same user.
Runs asynchronously — does not block the WebSocket path.

Free-exhausted users (#6083) get a synthetic score of 1.0 instead of
the LLM classifier, then follow the same graduated escalation pipeline.

## Internal functions

### `_get_classify_user_purpose() -> Callable[..., Any]`

### `_get_send_notification() -> Callable[..., Any]`

### `_normalize_speech_source(source: str) -> str`

### `_redis_key(uid: str, source: str) -> str`

Redis sorted set key for a user's speech minute buckets.

### `_bucket_key(uid: str, source: str) -> str`

### `_classifier_lock_key(uid: str) -> str`

Redis key to deduplicate concurrent classifier runs.

### `_release_lock(key: str, token: str) -> None`

Release a Redis lock only if we still own it (compare-and-delete).

### `_is_unlimited_tier(plan: Optional[PlanType | str]) -> bool`

True for paid unlimited-transcription tiers (Unlimited/unlimited_v2, legacy Neo,
Operator, Architect) — the plans whose monthly transcription allowance is unbounded.
Free and Plus (bounded monthly cap) stay on the default tier. Robust to ``None`` and to
plans passed as raw strings (PlanType is a str enum).

### `_as_utc(dt: datetime) -> datetime`

Normalize a datetime to aware UTC for comparisons with datetime.now(timezone.utc).

### `_coerce_restrict_until(value: Any) -> Optional[datetime]`

Coerce a stored restrict_until into an aware UTC datetime.

Firestore returns timestamp fields as datetime, but a string (older write,
admin console, import) must not silently disable expiry: an unparseable or
absent value is treated as unknown so callers fail safe (never assume a
restriction is still active on malformed data).

### `_retry_after_seconds_from_restrict_until(restrict_until: Any) -> int | None`

### `_dg_budget_key(uid: str) -> str`

Redis key for daily DG budget counter. Auto-expires at end of UTC day.

### `async _send_fair_use_notification(uid: str, action: str, case_ref: str = '') -> None`

Send in-app push notification about fair-use enforcement.
