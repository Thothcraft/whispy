# `mobile_performance_telemetry.dart`

<small>`utils/analytics/mobile_performance_telemetry.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/analytics/mobile_performance_telemetry.dart)</small>

## class `MobilePerformanceTelemetry extends NavigatorObserver`

Bounded aggregates of Flutter frames. These measure rendering, not network
readiness, native hangs, battery use, or whether content was useful.

### `attach()`

### `_onPointer(PointerEvent event)`

### `dispose()`

### `setForeground(bool value)`

### `setHomeTab(int tab)`

The Home shell switches tabs without a route change.

### `_refreshLag()`

### `didChangeTop(Route<dynamic> topRoute, Route<dynamic>? previousTopRoute)`

### `_begin(String surface)`

### `_timings(List<FrameTiming> timings)`

### `observeFrame(int totalMicroseconds)`

### `flush()`

### `_send(String name, Map<String, dynamic> properties)`
