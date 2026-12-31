# `echarts_timeline.dart`

<small>`thoth/widgets/echarts_timeline.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/thoth/widgets/echarts_timeline.dart)</small>

## class `EdgeTimelineChart extends StatefulWidget`

Apache ECharts timeline rendered in a WebView — the same library and
option shape the desktop app uses (coverage bar, per-lane event scatter,
observation-count line, inside+slider dataZoom for pinch/scroll zoom).
`echarts.min.js` is bundled as an asset so the chart works fully offline.

## class `_EdgeTimelineChartState extends State<EdgeTimelineChart>`

### `initState()`

### `_boot()`

### `_startWebView()`

### `setState(()`

### `didUpdateWidget(EdgeTimelineChart oldWidget)`

### `_push()`

### `_option()`

### `_tooltipJs(String fn)`

ECharts formatter functions can't cross jsonEncode — register them in
[_fns] and emit a sentinel string that [_push] swaps for raw JS.

### `_fallback(BuildContext context)`

Fallback minute strip used when no WebView implementation exists —
keeps tap/extend selection semantics identical to chart clicks.

### `build(BuildContext context)`
