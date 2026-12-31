# `action_item_notification_handler.dart`

<small>`services/notifications/action_item_notification_handler.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/notifications/action_item_notification_handler.dart)</small>

## class `ActionItemNotificationHandler`

Shared handler for action item notifications

### `cancelNotification(String actionItemId)`

Cancel a scheduled notification for an action item

### `handleReminderMessage(Map<String, dynamic> data, String channelKey)`

Handle action item reminder data message

### `handleUpdateMessage(Map<String, dynamic> data, String channelKey)`

Handle action item update data message

### `handleDeletionMessage(Map<String, dynamic> data)`

Handle action item deletion data message

### `handleBatchDeletionMessage(Map<String, dynamic> data)`

Handle bulk action item deletion data message. Backend packs ids into a
comma-joined string because FCM data values must be strings; we just
fan out cancellation client-side — no network involved.
