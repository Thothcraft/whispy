# `notifications.dart`

<small>`services/notifications.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/notifications.dart)</small>

## class `NotificationUtil`

### `initializeNotificationsEventListeners()`

### `initializeIsolateReceivePort()`

### `onActionReceivedMethod(ReceivedAction receivedAction)`

### `onActionReceivedMethodImpl(ReceivedAction receivedAction)`

### `navigateToFromFcmData(Map<String, dynamic> data)`

Extract a chat/conversation deep-link from an FCM data map.
Returns null when `navigate_to` is missing, empty, or not a String.

### `routeFromFcmData(Map<String, dynamic> data)`

### `_handleAppLinkOrDeepLink(Map<String, dynamic> payload)`

### `triggerFallNotification()`
