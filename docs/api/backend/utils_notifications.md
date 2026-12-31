# `utils.notifications`

<small>`utils/notifications.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/notifications.py)</small>

**`IOS_BUNDLE_ID`** = `'com.friend-app-with-wearable.ios12'`

**`PERMANENT_FAILURE_CODES`** = `frozenset(['UNREGISTERED', 'INVALID_REGISTRATION_TOKEN', 'NOT_FOUND'])`


## Functions

### `send_notification(user_id: str, title: str, body: str, data: Optional[Dict[str, Any]] = None, tokens: Optional[List[str]] = None) -> None`

Send notification to all user's devices. Optionally pass pre-fetched tokens to avoid DB lookup.

### `send_notification_result(user_id: str, title: str, body: str, data: Optional[Dict[str, Any]] = None, tokens: Optional[List[str]] = None) -> int`

send_notification with the successful-send count returned.

The self-heal wedge nudge must distinguish a delivered push from an
undeliverable one (no tokens, or every send rejected), which
``send_notification``'s ``None`` return cannot express.

### `async send_notification_async(user_id: str, title: str, body: str, data: Optional[Dict[str, Any]] = None, tokens: Optional[List[str]] = None) -> None`

Async counterpart used by event-loop callers while preserving the sync public API.

### `send_client_displayed_notification(user_id: str, title: str, body: str, data: Optional[Dict[str, Any]] = None, tokens: Optional[List[str]] = None) -> None`

Send a chat/plugin answer push that Flutter renders with BigText on Android (#4375).

Android: data-only (no system tray fallback) so the client can show BigText.
iOS: APNS alert with title/body. Both carry ``push_type=chat_answer`` and
``navigate_to`` in the data map for deep-linking.

### `async send_client_displayed_notification_async(user_id: str, title: str, body: str, data: Optional[Dict[str, Any]] = None, tokens: Optional[List[str]] = None) -> int`

Async chat push boundary; return provider-accepted count, not device display (#4375).

### `async send_subscription_paid_personalized_notification(user_id: str, data: Optional[Dict[str, Any]] = None) -> None`

Send a personalized notification to all user's devices when unlimited subscription is purchased

### `async send_credit_limit_notification(user_id: str) -> None`

Send a personalized credit limit notification if not sent recently

### `async send_silent_user_notification(user_id: str) -> None`

Send a notification if a basic-plan user is silent for too long.

### `send_training_data_submitted_notification(user_id: str) -> None`

Send a notification when user submits their training data opt-in request.

### `async send_bulk_notification(user_tokens: List[str], title: str, body: str) -> None`

Send notification to multiple users in batches.

### `send_app_review_reply_notification(reviewer_uid: str, app_owner_uid: str, reply_body: str, app_id: str, app_name: str)`

Sends a notification to a user when their app review receives a reply.

### `send_new_app_review_notification(app_owner_uid: str, reviewer_uid: str, app_id: str, app_name: str, review_body: str)`

Sends a notification to the app owner when a new review is submitted.

### `send_action_item_data_message(user_id: str, action_item_id: str, description: str, due_at: str, *, completed: bool = False, status: Optional[str] = None, deleted: bool = False)`

Sends a data-only FCM message for action item reminder scheduling.
The app receives this in the background and schedules a local notification.

### `send_apple_reminders_sync_push(user_id: str, action_items: List[Dict[str, Any]]) -> bool`

Sends a single silent push notification with a batch of action items to sync to Apple Reminders.
This avoids iOS throttling that occurs when sending multiple rapid silent pushes.

Args:
    user_id: The user's Firebase UID
    action_items: List of dicts, each with 'id', 'description', and optional 'due_at'

Returns:
    bool: True if notification was sent successfully

### `async send_apple_reminders_sync_push_async(user_id: str, action_items: List[Dict[str, Any]]) -> bool`

Async Apple Reminders push boundary for event-loop callers.

### `send_merge_completed_message(user_id: str, merged_conversation_id: str, removed_conversation_ids: List[str]) -> None`

Sends a data-only FCM message when conversation merge completes.

The app receives this and:
- Foreground: Shows toast "Conversations merged successfully"
- Background: Shows local notification

Args:
    user_id: The user's Firebase UID
    merged_conversation_id: ID of the primary (merged) conversation
    removed_conversation_ids: List of secondary conversation IDs that were removed

### `send_important_conversation_message(user_id: str, conversation_id: str)`

Sends a data-only FCM message when a long conversation (>30 min) completes.

The app receives this and:
- Shows a local notification: "You just had an important convo, click to share summary"
- On tap: navigates to conversation detail with share sheet auto-open

Args:
    user_id: The user's Firebase UID
    conversation_id: ID of the completed conversation

### `send_action_item_update_message(user_id: str, action_item_id: str, description: str, due_at: str)`

Sends a data-only FCM message when an action item is updated.
The app receives this and reschedules the local notification.

### `send_action_item_deletion_message(user_id: str, action_item_id: str)`

Sends a data-only FCM message when an action item is deleted.
The app receives this and cancels the scheduled local notification.

### `sync_action_item_reminder(user_id: str, action_item_id: str, description: str, completed: bool, due_at: Optional[Union[datetime, str]], *, status: Optional[str] = None, deleted: bool = False)`

Reconcile the client-scheduled reminder after an action item is created or updated (#5085).

The mobile client schedules a local reminder from the action-item update/data message and
cancels it on the 'action_item_delete' message. The reminder must be cancelled when the task is
completed, explicitly non-active, deleted, or undated; only an active (or legacy status-absent)
task with a due date is (re)scheduled. Reusing send_action_item_deletion_message is intentional: the client treats it as
"cancel the scheduled local notification by id", not as a task deletion.

### `send_action_items_batch_deletion_message(user_id: str, action_item_ids: List[str])`

Bulk equivalent of send_action_item_deletion_message — one FCM data
message per chunk of ids (chunked to stay under FCM's 4KB data payload
ceiling) instead of one message per id. The app splits the comma-joined
ids and cancels each scheduled local notification client-side.

### `send_action_item_created_notification(user_id: str, action_item_description: str)`

Sends a notification when a new action item is created via the agentic chat.
This provides confirmation that the task was successfully added.

### `send_action_item_completed_notification(user_id: str, action_item_description: str)`

Sends a notification when a user completes an action item via the agentic chat.
This provides positive feedback and confirmation of task completion.

## Internal functions

### `_get_user(uid: str) -> Any`

### `_generate_tag(content: str) -> str`

Generate a 16-char hash tag for deduplication.

### `_generate_notification_tag(user_id: str, title: str, body: str, data: Optional[Dict[str, Any]] = None) -> str`

Generate a tag for notification deduplication based on content.

### `_build_android_config(tag: str, priority: str = 'normal', is_data_only: bool = False) -> messaging.AndroidConfig`

Build Android configuration with deduplication.

### `_build_apns_config(tag: str, is_background: bool = False, *, alert_title: Optional[str] = None, alert_body: Optional[str] = None) -> messaging.APNSConfig`

Build APNs configuration with deduplication.

When ``alert_title`` / ``alert_body`` are set (client-displayed chat answers),
emit an explicit APNS alert because the FCM top-level ``notification`` is
omitted so Android can render BigText locally (#4375).

### `_build_webpush_config(tag: str, title: Optional[str] = None, body: Optional[str] = None, link: Optional[str] = None) -> messaging.WebpushConfig`

Build WebPush configuration for browser notifications.

Note: WebpushNotification must explicitly include title/body because
browsers use webpush.notification instead of the top-level notification
when the webpush block is present.

fcm_options.link must be an absolute HTTPS URL - relative paths will cause
FCM to reject the entire message batch with 'WebpushFCMOptions.link must be a HTTPS URL'.

### `_stringify_fcm_data(data: Optional[Dict[str, Any]]) -> Dict[str, str]`

FCM data payloads require string values.

### `_build_message(token: str, tag: str, notification: Optional[messaging.Notification] = None, data: Optional[Dict[str, Any]] = None, is_background: bool = False, priority: str = 'normal', *, client_displayed: bool = False, display_title: Optional[str] = None, display_body: Optional[str] = None) -> messaging.Message`

Build a complete FCM message with proper platform configs.

``client_displayed`` omits the top-level FCM notification so Android can
render a local BigText shade entry, while APNS still carries an alert for
iOS system trays (#4375).

### `_send_messages(messages: List[messaging.Message]) -> Any`

Send one FCM batch through the synchronous Firebase Admin SDK.

### `_collect_send_results(response: Any, tokens: List[str]) -> Tuple[int, List[str]]`

Return the successful-send count and permanently invalid tokens.

### `_emit_tokens_invalidated(user_id: str, count: int) -> None`

Analytics-only signal that permanent-failure tokens were just removed.

Feeds churn/re-engagement analysis: an `invalidated` event without a later
`registered` means the uid has no deliverable push token. Bulk sends carry
no uid, so this intentionally fires only on per-user send paths.

### `_send_to_user(user_id: str, tag: str, notification: Optional[messaging.Notification] = None, data: Optional[Dict[str, Any]] = None, is_background: bool = False, priority: str = 'normal', tokens: Optional[List[str]] = None, *, client_displayed: bool = False, display_title: Optional[str] = None, display_body: Optional[str] = None) -> int`

Send a message to all user's devices using batch send. Returns count of successful sends.

### `async _send_to_user_async(user_id: str, tag: str, notification: Optional[messaging.Notification] = None, data: Optional[Dict[str, Any]] = None, is_background: bool = False, priority: str = 'normal', tokens: Optional[List[str]] = None, *, client_displayed: bool = False, display_title: Optional[str] = None, display_body: Optional[str] = None) -> int`

Async boundary for the synchronous token store and Firebase Admin SDK.

### `_build_apple_reminders_sync_message(user_id: str, action_items: List[Dict[str, Any]]) -> Optional[Tuple[str, Dict[str, str]]]`

Build the shared Apple Reminders payload and collapse tag.
