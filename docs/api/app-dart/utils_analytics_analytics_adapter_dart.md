# `analytics_adapter.dart`

<small>`utils/analytics/analytics_adapter.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/analytics/analytics_adapter.dart)</small>

## class `AnalyticsAdapter`

Provider-agnostic primitives every analytics SDK wrapper must satisfy.

Adding a new analytics SDK is one file under `analytics/adapters/` plus
a single `AnalyticsManager.configure(...)` call at boot. No call site in
the rest of the app needs to know which adapter is active.

### `registerSuperProperties(Map<String, Object> properties)`

Register properties that attach to every subsequent event (PostHog super
properties). Default is a no-op so test fakes and SDKs without this
concept do not need an override.
