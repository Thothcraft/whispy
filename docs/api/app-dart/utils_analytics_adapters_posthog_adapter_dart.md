# `posthog_adapter.dart`

<small>`utils/analytics/adapters/posthog_adapter.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/analytics/adapters/posthog_adapter.dart)</small>

## Functions

### `_serialize(Future<void> Function() operation)`

### `_background(Future<void> Function() operation)`

### `unawaited(_serialize(operation).catchError((Object _)`

### `_stampAttribution(String eventName, Map<String, Object> properties)`

SDK-boundary attribution stamping. Churn/retention analysis needs a
`platform` field and a `trigger` classification (user/background/system)
on every event reaching PostHog. These carry no user content, so they are
attached here — after the manager's privacy masking — rather than inside
the governed typed-emission boundary (C7 pins that payload exactly).

### `isBooleanFeatureEnabledCached(String key)`

### `isBooleanFeatureEnabled(String key)`

### `getFeatureFlagVariant(String key)`

### `_reloadOmiFlags()`

A failed or superseded fetch keeps the previous Omi answer for this identity.

### `getFeatureFlagPayload(String key)`

### `registerSuperProperties(Map<String, Object> properties)`

### `enable()`

### `disable()`

### `reset()`
