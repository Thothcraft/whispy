# `utils.notification_dispatch`

<small>`utils/notification_dispatch.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/notification_dispatch.py)</small>

Typed notification intents and the single policy-aware delivery boundary.

This module is intentionally small: ``utils.notifications`` remains the FCM
transport while migrations move producers here one family at a time. Policy
belongs here so a producer cannot accidentally choose a different rate limit
or bypass it by calling another router's helper.

**`APP_NOTIFICATION_LIMIT`** = `10`

**`APP_NOTIFICATION_WINDOW_SECONDS`** = `3600`

**`APP_NOTIFICATION_RATE_LIMIT_POLICY`** = `'integration-notification'`


## class `NotificationKind(str, Enum)`

- **`PROACTIVITY_V2`** = `'proactivity_v2'`
- **`APP_INTEGRATION`** = `'app_integration'`
- **`CAPTURE_RECOVERY`** = `'capture_recovery'`
- **`IMPORT_JOB`** = `'import_job'`
- **`ACTION_ITEM_REMINDER`** = `'action_item_reminder'`
- **`CONVERSATION_MERGE`** = `'conversation_merge'`
- **`PAYMENT_RECOVERY`** = `'payment_recovery'`
- **`TRIAL_ENDING`** = `'trial_ending'`

## class `NotificationPolicy(str, Enum)`

- **`DIRECT`** = `'direct'`
- **`EXTERNAL_APP_HOURLY`** = `'external_app_hourly'`

## class `NotificationDispatchStatus(str, Enum)`

- **`DISPATCHED`** = `'dispatched'`
- **`SUPPRESSED`** = `'suppressed'`
- **`FAILED`** = `'failed'`

## class `NotificationIntent`

A producer's delivery request, before policy or transport decisions.

Decorators: `dataclass(frozen=True)`

- **`user_id`** = `str`
- **`title`** = `str`
- **`body`** = `str`
- **`source`** = `str`
- **`kind`** = `NotificationKind`
- **`policy`** = `NotificationPolicy`
- **`data`** = `Mapping[str, Any]`
- **`app_id`** = `Optional[str]`

### `app_integration(cls, *, user_id: str, app_name: str, app_id: str, message: str, target: str = 'app', source: str, policy: NotificationPolicy = NotificationPolicy.DIRECT) -> 'NotificationIntent'`

`@classmethod`

## class `NotificationRateLimit`

Decorators: `dataclass(frozen=True)`

- **`limit`** = `int`
- **`remaining`** = `int`
- **`reset_seconds`** = `int`
- **`retry_after_seconds`** = `int`

### `headers(self) -> dict[str, str]`

## class `NotificationDispatchOutcome`

Decorators: `dataclass(frozen=True)`

- **`status`** = `NotificationDispatchStatus`
- **`rate_limit`** = `Optional[NotificationRateLimit]`
- **`reason`** = `Optional[str]`
- **`delivered`** = `Optional[int]`

## class `NotificationDispatcher`

Own notification policy decisions, then delegate accepted intents to FCM.

### `__init__(self, *, reserve: RateLimitReserve = _default_reserve, sync_delivery: SyncDelivery = _default_sync_delivery, async_delivery: AsyncDelivery = _default_async_delivery, clock: Clock = _utc_now, deletion_blocks: Optional[Callable[[str], bool]] = None) -> None`

### `dispatch(self, intent: NotificationIntent) -> NotificationDispatchOutcome`

### `async dispatch_async(self, intent: NotificationIntent) -> NotificationDispatchOutcome`

**Internal methods**

### `_deletion_outcome(self, intent: NotificationIntent) -> Optional[NotificationDispatchOutcome]`

### `_apply_policy(self, intent: NotificationIntent) -> Optional[NotificationDispatchOutcome]`

## Functions

### `dispatch_notification(intent: NotificationIntent) -> NotificationDispatchOutcome`

### `async dispatch_notification_async(intent: NotificationIntent) -> NotificationDispatchOutcome`

### `dispatch_action_item_reminder(*, user_id: str, action_item_id: str, description: str, due_at: str, completed: bool = False, status: Optional[str] = None, deleted: bool = False) -> NotificationDispatchOutcome`

### `dispatch_merge_completed(user_id: str, merged_conversation_id: str, removed_conversation_ids: list[str]) -> NotificationDispatchOutcome`

## Internal functions

### `_utc_now() -> datetime`

### `_default_reserve(key: str, policy: str, limit: int, window: int) -> tuple[bool, int, int]`

### `_default_sync_delivery(user_id: str, title: str, body: str, data: Optional[dict[str, Any]]) -> Optional[int]`

### `async _default_async_delivery(user_id: str, title: str, body: str, data: Optional[dict[str, Any]]) -> Optional[int]`

### `_action_item_reminder_delivery(user_id: str, title: str, body: str, data: Optional[dict[str, Any]]) -> Optional[int]`

### `_merge_completed_delivery(user_id: str, title: str, body: str, data: Optional[dict[str, Any]]) -> Optional[int]`
