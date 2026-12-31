# `app.dart`

<small>`backend/schema/app.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/backend/schema/app.dart)</small>

## class `AppReview`

### `toJson()`

### `fromJsonList(List<dynamic> jsonList)`

## class `AuthStep`

### `toJson()`

## class `Action`

### `toJson()`

## class `ChatTool`

### `toJson()`

## class `ExternalIntegration`

### `getTriggerOnString()`

### `toJson()`

## class `AppUsageHistory`

### `toJson()`

## class `App`

### `getName()`

### `hasConversationsAccess()`

### `hasMemoriesAccess()`

### `hasTasksAccess()`

### `_sanitizeLegacyReviewDates(Map<String, dynamic> json)`

Legacy cached JSON (AppReview.toJson before the null-date fix) wrote null
review dates as '', which the strict generated parser rejects. Convert
them back to null so cached apps lists keep parsing.

### `fixReview(dynamic review)`

### `getFormattedPrice()`

### `getImageUrl()`

### `updateReviewResponse(String response, reviewId, DateTime respondedAt)`

### `isOwner(String uid)`

### `isUnderReview()`

### `isRejected()`

### `isDisabled()`

Latched by the backend after 72h of webhook failures. Distinct from
`enabled`, which is this user's install state: a disabled app cannot be
installed by anyone until its owner re-enables it.

### `getCategoryName()`

### `getLastUpdatedDate()`

Returns the most recent date (updated_at preferred, falls back to created_at)

### `getCapabilitiesFromIds(List<AppCapability> allCapabilities)`

### `toJson()`

### `getNotificationScopesFromIds(List<NotificationScope> allScopes)`

## class `Category`

### `toJson()`

## class `AppCapability`

### `toJson()`

## class `CapacityAction`

### `toJson()`

## class `TriggerEvent`

### `toJson()`

## class `NotificationScope`

### `toJson()`

## class `ProactiveNotification`

### `toJson()`

## class `PaymentPlan`

### `toJson()`

## class `AppApiKey`

### `toJson()`
