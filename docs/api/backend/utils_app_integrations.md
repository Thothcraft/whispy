# `utils.app_integrations`

<small>`utils/app_integrations.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/app_integrations.py)</small>

**`_RETRYABLE_DELIVERY_STATUSES`** = `frozenset({408, 425, 429})`

**`PROACTIVE_NOTI_LIMIT_SECONDS`** = `30`


## class `ExternalIntegrationFanoutError(RuntimeError)`

At least one durable finalization webhook did not acknowledge delivery.

## Functions

### `get_github_docs_content(repo = 'BasedHardware/omi', path = 'docs/doc')`

Recursively retrieves content from GitHub docs folder and subfolders using GitHub API.
Returns a dict mapping file paths to their raw content.

If cached, returns cached content. (24 hours)
So any changes to the docs will take 24 hours to be reflected.

### `async trigger_external_integrations(uid: str, conversation: Conversation, *, idempotency_key: str | None = None, require_delivery: bool = False, last_delivery_attempt: bool = False) -> list`

ON CONVERSATION CREATED — uses asyncio.gather + httpx (Lane 1).

Finalization workers provide a durable key so a lease replay can safely
retry an interrupted external fanout without creating a second effect.
They also require a delivery acknowledgement, preserving the existing
best-effort behavior for non-finalization callers.

`last_delivery_attempt` marks the finalization job's terminal attempt: the
retry budget is spent, so a failed delivery is dropped with telemetry
instead of failing the conversation's fanout one final time.

### `async trigger_realtime_integrations(uid: str, segments: list[dict], conversation_id: str | None, source: str | None = None, *, client_kind: ClientKind = 'unknown')`

### `async trigger_realtime_audio_bytes(uid: str, sample_rate: int, data: bytearray)`

### `send_app_notification(user_id: str, app_name: str, app_id: str, message: str, target: str = 'app')`

### `async send_app_notification_async(user_id: str, app_name: str, app_id: str, message: str, target: str = 'app') -> None`

Async notification boundary for realtime integration coordinators.

## Internal functions

### `_delivery_failure_is_retryable(status_code: int) -> bool`

Whether a non-2xx webhook response leaves the finalization job retryable.

### `_drop_exhausted_delivery(app_id: str, reason: str) -> None`

Give up on a delivery whose finalization job has no attempt left.

On the terminal attempt the job dead-letters no matter what this delivery
does, so keeping it retryable buys the webhook nothing and costs the user
the whole conversation: fanout never completes and the capture journey ends
in `failure`. An app endpoint answering 5xx for days (Cloudflare 530) took
every conversation of every user who installed it down with it, because
webhook health only auto-disables after 72h.

### `_notify_app_owner(app_id: str, title: str, body: str)`

Send a push notification to the app owner about webhook health.

### `_handle_webhook_health_action(app_id: str, action: int, error: str)`

Handle graduated response from webhook health tracking.
action: 0=nothing, 1=day1 warn, 2=day2 warn, 3=auto-disable,
4=redirect not followed (notify only)

### `_retrieve_contextual_memories(uid: str, user_context)`

### `_hit_proactive_notification_rate_limits(uid: str, app: App)`

### `_set_proactive_noti_sent_at(uid: str, app: App)`

### `_is_developer(uid: str) -> bool`

A user with at least one developer API key is treated as a developer and
is exempt from the daily proactive-notification cap (#3346), so building and
testing an app is not throttled. Result is cached (in ``utils.dev_cache``, and
invalidated on dev-key changes) to keep the cap check off the Firestore hot
path. Fails closed (treats the user as a non-developer, and does not cache the
failure) so a lookup error never silently lifts the cap for everyone.

### `_user_day_zone(uid: str)`

The zone whose calendar day the proactive budget is counted in.

### `_proactive_daily_cap_reached(uid: str) -> bool`

True when the user has already received the day's allotment of proactive
notifications. Counts every proactive source together (mentor + third-party
apps) against one per-user daily budget, and exempts developers (#3346).

### `_process_proactive_notification(uid: str, app: App, data)`

Process proactive notifications for external/third-party apps.

``data`` is the webhook response's ``notification`` object. The realtime
webhook contract (docs/doc/developer/apps/Notifications.mdx) documents a
response shape without one — "Response (when no notification needed):
{"session_id": ...}" — so an absent payload is a documented no-op, not an
error. The dispatcher below already skips that shape before calling here;
the explicit ``is None`` arm keeps any other caller from logging it at
ERROR level, which is the exact signature this guard used to emit for
every no-notification webhook response in production.

### `async _async_trigger_realtime_audio_bytes(uid: str, sample_rate: int, data: bytearray)`

### `async _async_trigger_realtime_integrations(uid: str, segments: List[dict], conversation_id: str | None, source: str | None = None, *, client_kind: ClientKind = 'unknown') -> dict`
