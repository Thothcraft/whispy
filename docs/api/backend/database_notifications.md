# `database.notifications`

<small>`database/notifications.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/notifications.py)</small>

Notifications database module

Structure:
users/{uid}/fcm_tokens (subcollection)
  └── {device_key} (document)
      ├── token: "actual_token_value"
      ├── created_at: timestamp
      └── time_zone: "America/New_York"

users/{uid} always carries daily_summary_enabled and daily_summary_hour_local
once a time_zone or preference write has run (and after the one-time backfill).
Those two fields are the write-time form of the Python defaults True / 22.

**`DEFAULT_DAILY_SUMMARY_HOUR_LOCAL`** = `22`

**`DEFAULT_DAILY_SUMMARY_ENABLED`** = `True`

**`DEFAULT_MENTOR_NOTIFICATION_FREQUENCY`** = `0`


## Functions

### `save_token(uid: str, data: Dict[str, Any], *, firestore_client: Any = None) -> bool`

Store token in subcollection with device key as document ID
Structure: users/{uid}/fcm_tokens/{device_key}
Also maintains time_zone in main user document for backward compatibility
Migrates legacy fcm_token to subcollection. Returns False for a superseded write.

### `get_user_time_zone(uid: str) -> Optional[str]`

Get timezone from main user document

### `get_cached_user_time_zone(uid: str) -> Optional[str]`

The stored IANA zone for read-time labels, reused for 10 minutes per process.

Projected field read only. A missing zone is cached as absent too, so Home
rows without one never re-read per row. Callers treat ``None`` as UTC.

### `set_user_time_zone(uid: str, time_zone: str, *, firestore_client: Any = None) -> None`

Persist the client timezone and atomically fill absent schedule fields.

Tokenless clients need the same defaults as token registration to match the
indexed recipient query. Present values, including False and 0, are preserved.

### `resolve_user_timezone(uid: str) -> str`

Return a schedulable IANA timezone for ``uid``, or ``UTC`` when missing/unusable.

### `sync_user_time_zone_from_client(uid: str, request_tz: Optional[str]) -> str`

Persist a client-reported IANA timezone when it changes and return the resolved zone.

### `set_user_time_zone_if_missing(uid: str, time_zone: str, *, firestore_client: Any = None) -> bool`

Write ``time_zone`` on the user document only when it has none. Returns True when it wrote.

``save_token`` above is otherwise the only writer, and it runs from the mobile app's FCM
registration. A desktop-only owner never registers a token, so their document never carried
the field — and ``get_users_for_daily_summary_indexed`` selects users *by* it, so the
daily-summary cron never saw them. Mobile stays authoritative: a zone already present is never
replaced here.

### `get_daily_summary_depth(uid: str, *, firestore_client: Any = None) -> str`

Read the account's recap depth, including the brief default for older users.

### `set_daily_summary_depth(uid: str, depth: str, *, firestore_client: Any = None) -> bool`

Persist a validated depth without changing notification schedule fields.

### `daily_summary_schedule_defaults(user_data: Mapping[str, Any]) -> Dict[str, Any]`

Return write-time defaults for whichever schedule fields are absent.

Present values, including explicit ``False`` and hour ``0``, are never
included. Empty dict when both fields are already on the document.

### `get_daily_summary_hour_local(uid: str) -> int | None`

Get user's preferred daily summary hour in local time. Returns None if not set.

### `set_daily_summary_hour_local(uid: str, hour_local: int, *, firestore_client: Any = None) -> bool`

Set user's preferred daily summary hour in local time.

Args:
    uid: User ID
    hour_local: Hour in local timezone (0-23)

Returns:
    True if successful

### `get_daily_summary_enabled(uid: str) -> bool`

Check if daily summary is enabled for user. Enabled by default.

### `set_daily_summary_enabled(uid: str, enabled: bool, *, firestore_client: Any = None) -> bool`

Enable or disable daily summary for user.

### `get_mentor_notification_frequency(uid: str) -> int`

Get user's mentor notification frequency preference.
Returns 0-5 where:
- 0 = disabled
- 1 = ultra selective (least frequent)
- 3 = balanced (default)
- 5 = very proactive (most frequent)

Uses in-memory cache (30s TTL) + field projection to avoid reading the full
user doc every 1s per stream. (#5439 sub-task 2)

### `set_mentor_notification_frequency(uid: str, frequency: int) -> bool`

Set user's mentor notification frequency preference.

Args:
    uid: User ID
    frequency: Notification frequency (0-5)

Returns:
    True if successful

Raises:
    ValueError if frequency is not in valid range

### `get_all_tokens(uid: str, *, legacy_token: Optional[str] = None, user_document_loaded: bool = False) -> list[str]`

Get device and legacy tokens; reuse a selected owner document when supplied.

``user_document_loaded`` distinguishes an absent legacy field from an unread
owner, so even tokenless selected owners avoid another parent-document read.

### `remove_invalid_token(token: str) -> None`

Remove invalid token using collection group query (rare operation)

### `remove_bulk_tokens(tokens: list[str]) -> None`

Remove multiple invalid tokens efficiently using IN queries and batch deletes

### `get_users_token_in_timezones(timezones: list[str]) -> List[str]`

### `get_users_id_in_timezones(timezones: list[str]) -> List[Union[str, Tuple[str, List[str], Any]]]`

### `get_users_for_daily_summary_indexed(timezones: list[str], target_local_hour: int, *, firestore_client: Any = None) -> List[Tuple[str, DeferredTokens, Any]]`

Read only due owners using the existing schedule index.

The token slot carries the already-selected legacy token. The sender
resolves device tokens only before it creates a recap; existing, locked, dormant and
budget-deferred owners cost no FCM-token reads. Tokenless owners still get
their durable recap. Query errors propagate to the cohort coordinator so
it checkpoints the failed chunk instead of declaring a partial pass done.

## Internal functions

### `_typed_doc(doc: Any) -> Dict[str, Any]`

### `_update_summary_schedule(uid: str, patch: Dict[str, Any], *, only_if_timezone_missing: bool = False, firestore_client: Any = None) -> bool`

Fill absent defaults from the same snapshot whose write is committed.

Explicit fields remain authoritative; implicit defaults and desktop timezone
seeding must never overwrite a concurrent client choice.

### `_get_users_in_timezones(timezones: list[str], filter: str) -> List[Any]`

Query main user documents by timezone, then get tokens from subcollection and legacy field
