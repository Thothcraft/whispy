# `apple_reminders_service.dart`

<small>`services/integrations/apple_reminders_service.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/integrations/apple_reminders_service.dart)</small>

## class `AppleRemindersService`

### `_initBackgroundSyncHandler()`

### `_markActionItemExported(String actionItemId, String? appleReminderId)`

### `triggerSyncFromFCM(Map<String, dynamic> data)`

Trigger native sync from foreground when FCM data message is received.

### `hasPermission()`

### `requestPermission()`

### `getRemindersStatus(Map<String, String> mappings)`

Batch lookup reminder status by calendarItemIdentifier.

### `deleteReminderById(String calendarItemIdentifier)`

Delete a reminder by calendarItemIdentifier. Idempotent.

### `addActionItem(String actionItemDescription)`

## enum `AppleRemindersResult`

## extension `AppleRemindersResultExtension on AppleRemindersResult`
