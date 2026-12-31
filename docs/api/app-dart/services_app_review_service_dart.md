# `app_review_service.dart`

<small>`services/app_review_service.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/app_review_service.dart)</small>

## enum `AppReviewBadExperience`

## class `AppReviewService`

Coordinates respectful, platform-owned app review requests.

This service does not try to infer whether a user rated the app. Store
surfaces deliberately do not expose that information. A request attempt is
reserved locally immediately before entering the native request plugin. An
unavailable store still consumes the in-memory session latch, while a
request failure consumes the durable anti-hammering budget.

### `recordBadExperience(AppReviewBadExperience category)`

Saves only the latest local timestamp for a user-visible bad experience.

### `_requestReviewSerialized(AppReviewMoment moment, bool Function() isStillAppropriate)`

### `_storage()`

### `_loadState(SharedPreferences storage, DateTime now)`

### `_persistState(SharedPreferences storage, _ReviewState state)`

### `_validateState(_ReviewState state, DateTime now)`

### `validTimestamp(int? timestamp)`

### `_safeLifecycleCheck(bool Function() check)`

### `_safeString(String Function() getter)`

### `_opportunity(String moment, AppReviewDecision decision)`

### `_finished(String moment, String result)`

### `_telemetrySafe(String eventName, Map<String, Object> properties)`

### `_localDayKey(DateTime instant)`

### `_isDayKey(String value)`

### `_productionTelemetry(String eventName, Map<String, Object> properties)`

## class `_StoredAttempt`

## class `_ReviewState`
