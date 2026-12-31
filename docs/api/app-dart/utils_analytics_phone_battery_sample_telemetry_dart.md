# `phone_battery_sample_telemetry.dart`

<small>`utils/analytics/phone_battery_sample_telemetry.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/analytics/phone_battery_sample_telemetry.dart)</small>

## enum `PhoneBatterySamplingTrigger`

## class `PhoneBatterySampleTelemetry with WidgetsBindingObserver`

Phone snapshots only. Reuses the foreground timer and lifecycle callbacks.
The locally stored baseline belongs to one identity on this installation;
it survives upgrades, but never consent or identity changes. No native
subscriptions are opened. Unsupported thermal/charging coverage stays null.

### `_snapshotElapsed(Map<String, Object?>? battery)`

### `Function() _elapsedClock()`

### `_record(String? raw)`

### `_observedBuild()`

### `start()`

### `_write(Future<void> Function() action)`

### `_clearBaseline() => _write(()`

### `unawaited(_clearBaseline().catchError((Object _)`

### `_onConsentChanged()`

### `_updateTimer()`

### `_observeClocks(int wallMs, int elapsedMs)`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `recordPassiveCharging(bool charging)`

May be called by an already delivered *phone* charging callback. Endpoints
never call this. No callback observed means null, never continuous coverage.

### `_observeBuild(String? build, int atMs)`

### `_sample(PhoneBatterySamplingTrigger trigger)`

### `dispose()`
