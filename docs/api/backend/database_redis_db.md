# `database.redis_db`

<small>`database/redis_db.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/redis_db.py)</small>

**`APPROVAL_JTI_CONSUME_TTL_SECONDS`** = `900`

**`T`** = `TypeVar('T')`

**`_MAX_LEGACY_LITERAL_CHARS`** = `64 * 1024`

**`_SET_APP_REVIEW_CACHE_LUA`** = `r.register_script("\nlocal raw = redis.call('GET', KEYS[1])\nlocal reviews = {}\nif raw then\n    local ok, decoded = pc`

**`PROACTIVE_MESSAGE_CHANNEL`** = `'proactive_message:listen'`

**`PAYMENT_RECOVERY_NOTIFICATION_TTL_SECONDS`** = `90 * 24 * 60 * 60`

**`TRIAL_ENDING_NOTIFICATION_TTL_SECONDS`** = `60 * 24 * 60 * 60`

**`CONVERSATION_SUMMARY_APPS_KEY`** = `'conversation_summary_app_ids'`

**`_RATE_LIMIT_LUA`** = `r.register_script("\nlocal key = KEYS[1]\nlocal window = tonumber(ARGV[1])\nlocal current = redis.call('INCR', key)\nif `

**`_RATE_LIMIT_RESERVE_LUA`** = `r.register_script("\nlocal key = KEYS[1]\nlocal window = tonumber(ARGV[1])\nlocal limit = tonumber(ARGV[2])\nlocal curre`

**`_RATE_LIMIT_RELEASE_LUA_SOURCE`** = `"\nlocal key = KEYS[1]\nlocal current = tonumber(redis.call('GET', key) or '0') or 0\nif current <= 1 then\n    redis.ca`

**`_RATE_LIMIT_RELEASE_LUA`** = `r.register_script(_RATE_LIMIT_RELEASE_LUA_SOURCE)`

**`_TTS_RATE_LIMIT_LUA`** = `r.register_script("\nlocal burst_key = KEYS[1]\nlocal daily_key = KEYS[2]\nlocal now_ms = tonumber(ARGV[1])\nlocal windo`

**`TASK_SHARE_TTL`** = `60 * 60 * 24 * 30`

**`CHAT_SHARE_TTL`** = `60 * 60 * 24 * 30`

**`_NOTIFICATIONS_JOB_RUN_LOCK_KEY`** = `'notifications_job:run_lock'`

**`_RELEASE_NOTIFICATIONS_JOB_RUN_LOCK_LUA`** = `r.register_script("\nif redis.call('get', KEYS[1]) == ARGV[1] then\n    return redis.call('del', KEYS[1])\nelse\n    ret`


## Functions

### `try_catch_decorator(func: Callable[..., T]) -> Callable[..., Optional[T]]`

Wrap func so any exception is logged and returns None (fail-open).

The wrapped callable returns Optional[T] because a failure yields None even
when the underlying function's declared return type is T. Callers must narrow
away None before treating the result as T.

### `get_generic_cache(path: str) -> Any`

`@try_catch_decorator`

### `set_generic_cache(path: str, data: object, ttl: int) -> None`

`@try_catch_decorator`

Write a generic cache entry with an explicitly selected TTL.

### `delete_generic_cache(path: str) -> None`

`@try_catch_decorator`

### `set_app_cache_by_id(app_id: str, app: Dict[str, Any]) -> None`

### `get_app_cache_by_id(app_id: str) -> Optional[Dict[str, Any]]`

### `delete_app_cache_by_id(app_id: str) -> None`

### `is_username_taken(username: str) -> bool`

Check if username is taken by checking if it exists in the username:uid mapping

### `get_uid_by_username(username: str) -> Optional[str]`

Get the UID that owns this username

### `save_username(username: str, uid: str) -> None`

Save username and add to owner's set

### `set_app_usage_count_cache(app_id: str, count: int) -> None`

### `get_app_usage_count_cache(app_id: str) -> Optional[int]`

### `set_app_money_made_amount_cache(app_id: str, amount: float) -> None`

### `get_app_money_made_amount_cache(app_id: str) -> Optional[float]`

### `set_app_usage_history_cache(app_id: str, usage: List[Dict[str, Any]]) -> None`

### `get_app_usage_history_cache(app_id: str) -> List[Dict[str, Any]]`

### `get_app_money_made_cache(app_id: str) -> Dict[str, Any]`

### `set_app_money_made_cache(app_id: str, money: Dict[str, Any]) -> None`

### `set_app_review_cache(app_id: str, uid: str, data: Dict[str, Any]) -> None`

### `get_specific_user_review(app_id: str, uid: str) -> Dict[str, Any]`

### `set_user_paid_app(app_id: str, uid: str, ttl: int) -> None`

### `get_user_paid_app(app_id: str, uid: str) -> Optional[str]`

### `set_user_app_subscription_customer_id(app_id: str, uid: str, customer_id: str) -> None`

Store the Stripe customer ID for a user's app subscription

### `get_user_app_subscription_customer_id(app_id: str, uid: str) -> Optional[str]`

Get the Stripe customer ID for a user's app subscription

### `enable_app(uid: str, app_id: str) -> bool`

### `disable_app(uid: str, app_id: str) -> None`

### `is_app_enabled(uid: str, app_id: str) -> bool`

### `get_enabled_apps(uid: str) -> List[str]`

### `get_app_reviews(app_id: str) -> Dict[str, Any]`

### `get_apps_reviews(app_ids: List[str]) -> Dict[str, Any]`

### `set_app_installs_count(app_id: str, count: int) -> None`

### `increase_app_installs_count(app_id: str) -> None`

### `decrease_app_installs_count(app_id: str) -> None`

### `get_apps_installs_count(app_ids: List[str]) -> Dict[str, int]`

### `cache_user_name(uid: str, name: str, ttl: int = 60 * 60 * 24 * 7) -> None`

### `cache_signed_url(blob_path: str, signed_url: str, ttl: int = 60 * 60) -> None`

### `get_cached_signed_url(blob_path: str) -> str`

### `get_cached_signed_url_ttl(blob_path: str) -> int`

Seconds the cached signed URL has left (0 when absent); the cache entry expires just before the signature.

### `delete_cached_signed_url(blob_path: str) -> None`

Evict a cached signed URL. Callers deleting the underlying blob must call
this too — a delete that leaves a still-live cached signed URL handing out
reads of a (now 404ing, or worse, since-overwritten) object is a bug.

### `cache_user_geolocation(uid: str, geolocation: Dict[str, Any]) -> None`

### `get_cached_user_geolocation(uid: str) -> Optional[Dict[str, Any]]`

### `delete_cached_user_geolocation(uid: str) -> None`

### `store_daily_summary_to_uid(summary_id: str, uid: str) -> None`

### `get_daily_summary_uid(summary_id: str) -> str`

### `remove_daily_summary_to_uid(summary_id: str) -> None`

### `store_conversation_to_uid(conversation_id: str, uid: str) -> None`

### `remove_conversation_to_uid(conversation_id: str) -> None`

### `get_conversation_uid(conversation_id: str) -> str`

Redis is a hint only; Firestore must authorize every public read.

### `add_public_conversation(conversation_id: str) -> None`

### `remove_public_conversation(conversation_id: str) -> None`

### `set_in_progress_conversation_id(uid: str, conversation_id: str, ttl: int = 300) -> None`

### `remove_in_progress_conversation_id(uid: str) -> None`

### `get_in_progress_conversation_id(uid: str) -> str`

### `set_conversation_meeting_id(conversation_id: str, meeting_id: str, ttl: int = 86400) -> None`

Store the meeting_id for a conversation. TTL defaults to 24 hours.

### `get_conversation_meeting_id(conversation_id: str) -> Optional[str]`

Retrieve the meeting_id associated with a conversation.

### `set_user_webhook_db(uid: str, wtype: str, url: str) -> None`

### `disable_user_webhook_db(uid: str, wtype: str) -> None`

### `enable_user_webhook_db(uid: str, wtype: str) -> None`

### `user_webhook_status_db(uid: str, wtype: str) -> Optional[bool]`

### `get_user_webhook_db(uid: str, wtype: str) -> str`

### `save_migrated_retrieval_conversation_id(conversation_id: str) -> None`

### `set_proactive_noti_sent_at(uid: str, *, app_id: str, ts: int, ttl: int = 30) -> None`

### `get_proactive_noti_sent_at(uid: str, app_id: str) -> Optional[int]`

### `get_proactive_noti_sent_at_ttl(uid: str, app_id: str) -> int`

### `publish_proactive_message(uid: str, app_id: str, title: str, message: str, conversation_id: Optional[str] = None) -> None`

`@try_catch_decorator`

### `async get_async_redis_client() -> Any`

### `incr_daily_notification_count(uid: str, tz: Optional[Any] = None) -> int`

`@try_catch_decorator`

Atomically increment the daily proactive-notification count for a user (mentor + third-party apps). Returns new count.

### `get_daily_notification_count(uid: str, tz: Optional[Any] = None) -> int`

`@try_catch_decorator`

Get the current daily proactive-notification count for a user (mentor + third-party apps).

### `set_user_preferred_app(uid: str, app_id: str) -> None`

Stores the user's preferred app ID.

### `get_user_preferred_app(uid: str) -> Optional[str]`

Retrieves the user's preferred app ID, if set.

### `clear_user_preferred_app(uid: str) -> None`

Removes the user's preferred app, so automatic processing runs Omi's own summary.

### `set_user_data_protection_level(uid: str, level: str) -> None`

`@try_catch_decorator`

Caches the user's data protection level.

### `get_user_data_protection_level(uid: str) -> Optional[str]`

`@try_catch_decorator`

Retrieves the user's cached data protection level.

### `cache_mcp_api_key(hashed_key: str, user_id: str, ttl: int = 3600) -> None`

`@try_catch_decorator`

### `cache_mcp_api_key_auth_context(hashed_key: str, user_id: str, scopes: Optional[List[str]] = None, key_id: Optional[str] = None, app_id: Optional[str] = None, memory_grant_seeded: bool = True, auth_context_version: int = MCP_API_KEY_AUTH_CONTEXT_VERSION, ttl: int = 3600) -> bool`

`@try_catch_decorator`

Caches the user_id, key identity, and scopes for a given MCP API key.

### `get_cached_mcp_api_key_user_id(hashed_key: str) -> Optional[str]`

`@try_catch_decorator`

Retrieves the user_id for a given hashed MCP API key from cache.

### `read_cached_mcp_api_key_auth_context(hashed_key: str) -> ApiKeyCacheReadResult`

Read auth context while distinguishing cache absence from failure.

### `get_cached_mcp_api_key_auth_context(hashed_key: str) -> Optional[Dict[str, Any]]`

Compatibility adapter returning data only for a successful cache hit.

### `delete_cached_mcp_api_key_strict(hashed_key: str) -> bool`

Confirm the revocation fence, then purge both MCP positive cache keys.

### `cache_dev_api_key(hashed_key: str, user_id: str, scopes: Optional[List[str]] = None, ttl: int = 3600, key_id: Optional[str] = None, app_id: Optional[str] = None, auth_context_version: int = DEV_API_KEY_AUTH_CONTEXT_VERSION) -> bool`

`@try_catch_decorator`

Caches Developer API key auth context for uid-only and memory app/key authorization.

### `read_cached_dev_api_key_data(hashed_key: str) -> ApiKeyCacheReadResult`

Read auth context while distinguishing cache absence from failure.

### `get_cached_dev_api_key_data(hashed_key: str) -> Optional[Dict[str, Any]]`

Compatibility adapter returning data only for a successful cache hit.

### `delete_cached_dev_api_key_strict(hashed_key: str) -> bool`

Confirm the revocation fence, then purge the Developer positive cache.

### `set_migration_status(uid: str, status: str, processed: Optional[int] = None, total: Optional[int] = None, error: Optional[str] = None) -> None`

### `set_auth_session(session_id: str, session_data: Dict[str, Any], ttl: int = 600) -> None`

`@try_catch_decorator`

Store auth session data with expiration (default 10 minutes)

### `get_auth_session(session_id: str) -> Optional[Dict[str, Any]]`

`@try_catch_decorator`

Retrieve auth session data

### `set_auth_code(auth_code: str, firebase_token: str, ttl: int = 300) -> None`

`@try_catch_decorator`

Store auth code with Firebase token (default 5 minutes)

### `get_auth_code(auth_code: str) -> Optional[str]`

`@try_catch_decorator`

Retrieve Firebase token by auth code

### `delete_auth_code(auth_code: str) -> None`

`@try_catch_decorator`

Delete used auth code

### `set_credit_limit_notification_sent(uid: str, ttl: int = 60 * 60 * 24) -> None`

Cache that credit limit notification was sent to user (24 hours TTL by default)

### `has_credit_limit_notification_been_sent(uid: str) -> bool`

Check if credit limit notification was already sent to user recently

### `set_silent_user_notification_sent(uid: str, ttl: int = 60 * 60 * 24) -> None`

Cache that silent user notification was sent to user (24 hours TTL by default)

### `has_silent_user_notification_been_sent(uid: str) -> bool`

Check if silent user notification was already sent to user recently

### `try_acquire_byok_llm_error_notification_lock(uid: str, provider: str, reason: str, ttl: int = 60 * 60 * 24) -> bool`

Return True once per BYOK provider/error reason per TTL window.

### `release_byok_llm_error_notification_lock(uid: str, provider: str, reason: str) -> None`

Release the dedupe lock so a failed notification can be retried.

### `claim_payment_recovery_notification(uid: str, invoice_id: str) -> bool`

Atomically claim one recovery push per owner and current Stripe invoice.

The 90-day bound comfortably covers Stripe webhook retries and dunning while
allowing a distinct later invoice its own notification. Unlike the optional
webhook event ledger, this marker also dedupes different event IDs for the
same invoice. Redis errors deliberately propagate so the webhook remains
retryable and cannot send without a confirmed claim.

### `claim_trial_ending_notification(uid: str, subscription_id: str, trial_end: int) -> bool`

Atomically claim one trial-ending reminder per subscription and trial end.

Stripe retries and replays of the same `trial_will_end` event send nothing twice; an
extended trial (new `trial_end`) earns its own reminder. Redis errors propagate so the
webhook stays retryable and never sends without a confirmed claim.

### `set_important_conversation_notification_sent(uid: str, conversation_id: str) -> None`

Mark that important conversation notification was sent for this conversation (no expiry - one-time per conversation)

### `has_important_conversation_notification_been_sent(uid: str, conversation_id: str) -> bool`

Check if important conversation notification was already sent for this conversation

### `get_conversation_summary_app_ids() -> List[str]`

`@try_catch_decorator`

Get list of conversation summary app IDs from Redis

### `add_conversation_summary_app_id(app_id: str) -> bool`

`@try_catch_decorator`

Add an app ID to the conversation summary apps set

### `remove_conversation_summary_app_id(app_id: str) -> bool`

`@try_catch_decorator`

Remove an app ID from the conversation summary apps set

### `check_rate_limit(key: str, policy: str, max_requests: int, window: int) -> tuple[bool, int, int]`

Check per-key rate limit using a single atomic Lua call.

Args:
    key: Rate limit subject (uid, ip, app_id:uid).
    policy: Policy name (used in Redis key namespace).
    max_requests: Maximum requests allowed in the window (after boost).
    window: Window size in seconds.

Returns:
    (allowed, remaining, retry_after_seconds)

### `reserve_rate_limit(key: str, policy: str, max_requests: int, window: int, *, redis_client: Any = None) -> tuple[bool, int, int]`

Atomically reserve one reversible slot without counting denied attempts.

Returns (allowed, remaining, reset_seconds); denied attempts never increment.

### `release_rate_limit(key: str, policy: str) -> None`

Release one previously admitted reversible rate-limit slot.

### `check_tts_rate_limit(uid: str, char_count: int, burst_limit: int = 50, burst_window_secs: int = 60, daily_char_limit: int = 10000, tz: Optional[Any] = None) -> tuple[int, int]`

Atomic per-user TTS rate limit check.

Returns (status, retry_after_seconds) where status is:
    0  — allow
    1  — burst window exceeded
    2  — daily character limit exceeded
   -1  — Redis error (fail-open: caller should allow the request)

### `check_tts_rate_limit_for_user(uid: str, char_count: int, burst_limit: int = 50, burst_window_secs: int = 60, daily_char_limit: int = 10000) -> tuple[int, int]`

check_tts_rate_limit with the user's own day resolved here.

resolve_user_timezone reads Firestore, so it must run inside the executor
this is handed to, never on the event loop of an async route.

### `try_acquire_listen_lock(uid: str, ttl: int = 7) -> bool`

Atomically try to acquire listen rate limit lock. Returns True if acquired (not rate limited), False if already rate limited.

### `try_acquire_client_device_write_lock(uid: str, client_device_id: str, ttl: int = 600) -> bool`

Throttle client_devices registry upserts to once per (uid, device) every `ttl` seconds.

### `try_acquire_user_platform_write_lock(uid: str, platform: str, ttl: int = 600) -> bool`

Return True once every `ttl` seconds per (uid, platform) to throttle
`last_active_platform` writes on chatty endpoints. The platform is part of
the key so switching platforms bypasses the throttle and records the
change immediately.

### `set_persona_update_timestamp(uid: str, tz: Optional[Any] = None) -> None`

Mark that user has updated personas (expires at the user's next midnight).

A UTC expiry frees the gate mid-afternoon west of UTC, which hands the user a
second persona regeneration inside one of their days.

### `can_update_persona(uid: str) -> bool`

Check if user can update personas (not updated since their last midnight)

### `set_speech_profile_duration(uid: str, duration: float) -> None`

`@try_catch_decorator`

Cache speech profile duration (write-ahead on upload)

### `get_speech_profile_duration(uid: str) -> Optional[float]`

`@try_catch_decorator`

Read the cached speech profile duration in seconds (0.0 if unset; None if
the read itself fails, per try_catch_decorator's fail-open contract).

### `store_task_share(token: str, uid: str, display_name: str, task_ids: List[str]) -> None`

`@try_catch_decorator`

Store a task share token in Redis with 30-day TTL.

### `get_task_share(token: str) -> Optional[Dict[str, Any]]`

`@try_catch_decorator`

Get task share data by token. Returns None if expired or not found.

### `try_accept_task_share(token: str, uid: str) -> bool`

`@try_catch_decorator`

Atomically mark a task share as accepted. Returns True on first acceptance, False if already accepted.

### `undo_accept_task_share(token: str, uid: str) -> None`

Rollback a task share acceptance (best-effort). Used when post-claim validation fails.

### `store_chat_share(token: str, uid: str, display_name: str, message_ids: List[str]) -> None`

Store a chat share token in Redis with 30-day TTL.

### `get_chat_share(token: str) -> Optional[Dict[str, Any]]`

`@try_catch_decorator`

Get chat share data by token. Returns None if expired or not found.

### `try_acquire_daily_summary_lock(uid: str, date: str, ttl: int = 60 * 60 * 2) -> bool`

Atomically acquire lock BEFORE expensive LLM work. Returns True if acquired, False if another job instance already holds it.

### `try_acquire_ai_profile_refresh_lock(uid: str, ttl: int = 10 * 60) -> bool`

Exclusive in-progress AI-profile refresh for one owner; released when the run ends.

### `try_acquire_ai_profile_auto_cooldown(uid: str, ttl: int = 60 * 60) -> bool`

At most one automatic AI-profile refresh attempt per owner per ``ttl``.

### `release_ai_profile_refresh_lock(uid: str) -> None`

### `try_acquire_daily_wear_lock(uid: str, date: str, ttl: int = 60 * 60 * 24) -> bool`

At most one wear FCM per uid per UTC day. True iff this caller may send.

### `release_daily_summary_lock(uid: str, date: str) -> None`

Release a day lock this process took but did not spend on generation.

The 2h TTL exists to stop two workers doing the same LLM work, not to bar the day.
A holder that declines before the LLM call (no conversations yet, nothing transcribed)
has done nothing worth protecting, and keeping the key would block every later attempt
— including the on-demand button and the cron tick that would have caught the day once
it had content.

### `release_token_lock(key: str, token: str) -> None`

Release a shared Redis lease only while the caller's token owns it.

### `try_acquire_notifications_job_run_lock(token: str, ttl: int = 55 * 60) -> bool`

Coalesce overlapping hourly notification runs (task timeout: 3600s).

True only when this token acquires the lease.

### `release_notifications_job_run_lock(token: str) -> None`

Token-fenced release; Redis failures leave expiry to the TTL.

### `set_credits_invalidation_signal(uid: str, ttl: int = 120) -> None`

`@try_catch_decorator`

Signal active WebSocket sessions to refresh credits immediately.

Called when subscription changes (Stripe webhook, upgrade, etc.).
Active transcribe loops check this on each 60s tick and force a Firestore refresh.
TTL is 2 min — long enough for all streams to see it on their next 60s tick.
Uses GET (not GETDEL) so multiple concurrent streams all see the signal.

### `check_credits_invalidation(uid: str) -> bool`

`@try_catch_decorator`

Check if credits need immediate refresh.

Returns True if invalidation signal is present (caller should refresh).
Uses GET (not GETDEL) so all concurrent streams for the same user see the signal.
The signal auto-expires via its TTL.

### `try_acquire_goal_extraction_lock(uid: str, ttl: int = 300) -> bool`

Per-user rate limit for goal extraction. Returns True if acquired (not rate limited).

### `try_acquire_conversation_goal_lock(uid: str, conversation_id: str, ttl: int = 3600) -> bool`

Idempotency lock: one goal extraction per conversation. Returns True if acquired.

### `release_conversation_goal_lock(uid: str, conversation_id: str) -> None`

Release a failed goal attempt so a durable first-open retry can rerun it.

### `try_consume_screen_frame_jti(jti: str, ttl: int = APPROVAL_JTI_CONSUME_TTL_SECONDS) -> bool`

Atomically consume a one-use approval jti. Returns True the first time a
given jti is seen, False on any replay. This is the writer's sole replay
defense (contract §5: "atomically consume jti (Redis SETNX with TTL)
before writing") — it must run before any bytes are written to GCS.

### `reserve_screen_frame_adjudication_attempt(uid: str, purpose: str, attempt_id: str, fingerprint: str, ttl: int = 86400) -> Optional[str]`

Atomically claim an (uid, purpose, attempt_id) idempotency slot.

Returns None if this is the first time this attempt has been seen (the
caller now owns processing it and must call
store_screen_frame_adjudication_response when done). Returns the
previously-stored fingerprint otherwise, so the caller can tell an
identical retry (same fingerprint — replay the stored response) from a
genuinely different request reusing the same attempt_id (different
fingerprint — 409).

### `get_screen_frame_adjudication_response(uid: str, purpose: str, attempt_id: str) -> Any`

Return the stored response for a completed attempt, or None if the
attempt is unknown or still in flight (reserved but not yet stored).

### `store_screen_frame_adjudication_response(uid: str, purpose: str, attempt_id: str, fingerprint: str, response: Any, ttl: int = 86400) -> None`

Record the finished response for an attempt already reserved above.

## Internal functions

### `_decode_redis_value(raw: Union[bytes, str]) -> str`

### `_fail_open_raw_text(text: str, reason: str) -> str`

### `_deserialize_cache_value(raw: Union[bytes, str, None]) -> Any`

Deserialize a Redis cache value using JSON, with safe fallback for legacy Python literals.

### `_serialize_cache_value(value: Any) -> str`

### `_cache_write_fail_open_reason(exc: BaseException) -> Optional[str]`

Bounded fail-open reason, or None when the caller must raise.

Match the redis-py class when it can be resolved. Fall back to the class
name only when that class is absent (redis-py typing drift). A same-named
exception from another module, including the builtin ``TimeoutError``, still
raises. ConnectionError subclasses other than the more specific rows above,
such as BusyLoadingError, map to connection_error.

### `_cache_set_fail_open(key: str, value: Any, ttl: Optional[int]) -> None`

Best-effort cache write. Redis maxmemory and connection-class faults must not 500 product requests.

### `_record_cache_write_skipped(key: str, reason: str) -> None`

### `_daily_notification_key(uid: str, tz: Optional[Any] = None) -> str`

Bucket the count by the user's own calendar day, not UTC's.

A UTC bucket rolls over mid-afternoon west of UTC, which hands the user a
second full allotment inside one of their days.

### `_seconds_until_next_midnight(tz: Optional[Any]) -> int`
