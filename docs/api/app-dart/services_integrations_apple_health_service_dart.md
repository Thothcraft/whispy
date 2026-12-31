# `apple_health_service.dart`

<small>`services/integrations/apple_health_service.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/integrations/apple_health_service.dart)</small>

## class `AppleHealthService`

### `hasPermission()`

Check if the app has permission to access health data

### `requestPermission()`

Request permission to access health data

### `probeAccess()`

Probe for actual read access. HealthKit's `requestAuthorization` succeeds
even when the user denies read permission (Apple hides read-auth status
for privacy), so this queries several data types over the last 90 days and
returns true only if at least one sample is readable — the only reliable
way to distinguish allow from deny.

### `connect()`

Connect to Apple Health with automatic permission handling

## enum `AppleHealthResult`

## extension `AppleHealthResultExtension on AppleHealthResult`
