# `database.webhook_health`

<small>`database/webhook_health.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/webhook_health.py)</small>

**`_HEALTH_TTL`** = `7 * 86400`

**`_CACHE_TTL`** = `60`

**`_SUCCESS_DEBOUNCE`** = `60`

**`_CACHE_MAX_SIZE`** = `10000`

**`ENDPOINT_REALTIME`** = `'realtime'`

**`ENDPOINT_CHAT_TOOL`** = `'chat_tool'`

**`ENDPOINT_MCP_TOOL`** = `'mcp_tool'`

**`_ALL_ENDPOINTS`** = `[ENDPOINT_REALTIME, ENDPOINT_CHAT_TOOL, ENDPOINT_MCP_TOOL]`

**`ACTION_NONE`** = `0`

**`ACTION_WARN_DAY1`** = `1`

**`ACTION_WARN_DAY2`** = `2`

**`ACTION_DISABLE`** = `3`

**`ACTION_REDIRECT_NOT_FOLLOWED`** = `4`

**`_REDIRECT_NOTICE_INTERVAL`** = `86400`

**`_RECORD_FAILURE_LUA`** = `"\nlocal key = KEYS[1]\nlocal now_ts = tonumber(ARGV[1])\nlocal status = ARGV[2]\nlocal error_msg = ARGV[3]\nlocal ttl =`

**`_RECORD_SUCCESS_LUA`** = `"\nlocal key = KEYS[1]\nlocal now_ts = tonumber(ARGV[1])\nlocal debounce_secs = tonumber(ARGV[2])\nlocal ttl = tonumber(`

**`_DEV_FAILURE_THRESHOLD`** = `100`

**`_DEV_RECORD_FAILURE_LUA`** = `"\nlocal key = KEYS[1]\nlocal now_ts = ARGV[1]\nlocal status = ARGV[2]\nlocal error_msg = ARGV[3]\nlocal ttl = tonumber(`

**`_DLQ_TTL`** = `7 * 86400`

**`_DLQ_MAX`** = `100`


## Functions

### `record_app_webhook_failure(app_id: str, status_code: int, error: str, endpoint: str = ENDPOINT_REALTIME) -> int`

Record a webhook failure for a marketplace app endpoint.

Returns graduated response action:
0 = no action, 1 = day1 warn, 2 = day2 warn, 3 = auto-disable,
4 = redirect not followed (notify only, never disables)

### `record_app_webhook_success(app_id: str, endpoint: str = ENDPOINT_REALTIME)`

Record a successful webhook delivery for a specific endpoint. Debounced atomically in Redis.

Uses a Lua script that bypasses debounce when a failure exists without a newer
success (recovery case). Works correctly across multiple pods.

### `clear_app_webhook_health(app_id: str)`

Clear all webhook health state for an app. Used on re-enable.

### `is_app_webhook_disabled(app_id: str) -> bool`

Check if an app's webhook has been auto-disabled. Cached in-memory for 60s.

### `get_app_webhook_health(app_id: str, endpoint: Optional[str] = None) -> Optional[Dict[str, Any]]`

Get health state for an app's webhook endpoint(s). Returns None if no data.

### `disable_app_in_firestore(app_id: str, error: str, failure_hours: int)`

Mark an app as disabled in Firestore due to webhook failures.

### `record_dev_webhook_failure(uid: str, wtype: object, status_code: int, error: str) -> bool`

Record a developer webhook failure. Returns True if threshold exceeded (should disable).

### `record_dev_webhook_success(uid: str, wtype: object)`

Record a successful developer webhook delivery. Resets failure state.

### `enqueue_dev_webhook_dlq(*, webhook_name: str, webhook_url: str, status_code: int, error: str, idempotency_key: Optional[str] = None, uid: Optional[str] = None, payload: Optional[Dict[str, Any]] = None) -> None`

Store a failed developer webhook for manual replay after retries are exhausted (#5488).

## Internal functions

### `_evict_oldest(d: Dict[str, Any]) -> None`

Drop the oldest 20% of entries by timestamp. Caller must hold _cache_lock.

### `_set_disabled_state(app_id: str, value: bool) -> None`

Record a disabled-state write and enforce the size cap. Caller must hold _cache_lock.

The is_app_webhook_disabled read path already caps the cache; the record/re-enable write paths
did not, so routing every write through here keeps the cache within _CACHE_MAX_SIZE on all paths.

### `_get_failure_script()`

### `_record_redirect_not_followed(app_id: str, status_code: int, endpoint: str) -> int`

Record a 3xx delivery without advancing the auto-disable clock.

We send webhooks with ``follow_redirects=False`` so a redirect cannot escape
the pinned destination IP, so a 3xx does mean the payload was not delivered.
It does not mean the developer's host is down — the host answered — and the
fix is a one-line URL change the developer can only make if they are told.
Scoring it as an outage instead auto-disabled apps whose servers were up,
with the reason recorded as an opaque ``HTTP 307``.

So a redirect notifies, repeatedly if it persists, and never disables. The
accepted cost is that an app left permanently redirecting keeps failing
delivery instead of being switched off; that is the developer's endpoint to
fix, and it is recoverable, which the auto-disable was not.

### `_get_success_script()`

### `_get_dev_failure_script()`

### `_record_dev_webhook_failure_fallback(uid: str, wtype_str: str, status_code: int, error: str) -> bool`

Non-Lua fallback for Redis clients without scripting (e.g. fakeredis in e2e).

Keep this behavior equivalent to ``_DEV_RECORD_FAILURE_LUA``: once a webhook
is already disabled, additional failures must not return True again because
callers use the True transition to send the auto-disable notification.
