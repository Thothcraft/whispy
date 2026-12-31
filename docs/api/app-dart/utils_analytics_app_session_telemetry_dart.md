# `app_session_telemetry.dart`

<small>`utils/analytics/app_session_telemetry.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/analytics/app_session_telemetry.dart)</small>

## enum `AppSessionStartKind`

## class `AppSessionTelemetry`

Owns the mobile app-session boundary.

A cold launch starts one session. A later session is started only after the
app has first entered the background, so repeated `resumed` callbacks do
not inflate the retention denominator.

### `recordColdStart()`

### `recordBackgrounded()`

### `recordResumed()`

### `_emit(AppSessionStartKind kind)`
