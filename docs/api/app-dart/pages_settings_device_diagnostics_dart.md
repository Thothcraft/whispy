# `device_diagnostics.dart`

<small>`pages/settings/device_diagnostics.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/device_diagnostics.dart)</small>

## class `DeviceDiagnostics extends StatefulWidget`

## class `_DeviceDiagnosticsState extends State<DeviceDiagnostics>`

### `initState()`

### `dispose()`

### `_loadAll()`

### `_loadDiagnostics()`

### `_loadCountersSince()`

### `_recentWindowStart(int countersSinceMs)`

### `_loadBatteryHistory()`

### `_startRssiStreaming()`

### `_stopRssiStreaming()`

### `_buildBundle()`

### `_exportDiagnostics()`

### `_trackSent(String json, Map<String, dynamic> bundle)`

### `_sendToSupport()`

### `_onRssiUpdate(int rssi)`

### `setState(()`

### `_formatUptime(int connectedAtMs)`

### `_rssiQuality(int rssi)`

### `build(BuildContext context)`

### `_buildRightNow()`

### `_buildWeek()`

The week verdict, then neutral counts. Lifetime counters read catastrophic after months of
pairing (10k+ reconnections), so the 7-day window leads and the lifetime numbers sit in the
footnote. A missing anchor still uses retained seven-day rows.

### `_buildRssiChart()`

### `_buildLineChartData()`

Fixed −100…−40 dBm over the last [_rssiWindowSecs], newest sample at the right edge, with the
axis labels on the left level with their grid lines.

### `_buildBatteryChart()`

### `_segmentButton(String label, bool active, VoidCallback onTap)`

### `_buildBatteryLineChartData(List<BleBatteryPoint> points)`

### `_buildDisconnectHistory()`

### `_formatEventTime(DateTime time)`

Month, day and time to the second: diagnostics compare events seconds apart, so this is
[OmiDateFormat]'s locale and 24-hour setting with seconds added.

### `_buildDisconnectRow(BleDisconnectEvent event)`

### `_badge(String label, Color color, Color background)`

### `_formatDurationMs(int ms)`

### `_formatReason(String reason)`

## class `_RssiPoint`

## class `_SendFailure implements Exception`

A failed support send whose failure event has not been emitted yet; the
single catch in `_sendToSupport` emits exactly one per failure. [statusCode]
is the real HTTP status, or 0 when no HTTP response was involved.

## enum `DiagnosticsSignal`

Signal quality bands. The quality word, the Right Now dot and the chart colour all come from
these, so the word and the colour can never disagree.

## class `DiagnosticsSummary`

## Functions

### `diagnosticsSignalFor(int rssi)`

### `diagnosticsSignalColor(int rssi) => switch (diagnosticsSignalFor(rssi))`

### `diagnosticsBatteryColor(int level)`
