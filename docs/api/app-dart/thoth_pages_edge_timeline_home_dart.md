# `edge_timeline_home.dart`

<small>`thoth/pages/edge_timeline_home.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/thoth/pages/edge_timeline_home.dart)</small>

## class `EdgeTimelineHome extends StatefulWidget`

## class `_EdgeTimelineHomeState extends State<EdgeTimelineHome> with WidgetsBindingObserver`

### `initState()`

### `_startPolling()`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `dispose()`

### `_rows(Object? value)`

### `_load()`

### `setState(()`

### `_showWindow(DateTime? end)`

### `_liveEnd()`

### `_pickDate()`

### `_isSelected(DateTime at)`

### `_laneOf(Map<String, dynamic> event)`

### `_openChat()`

### `_timeline(BuildContext context, Set<String> lanes)`

### `_details(BuildContext context)`

### `_looksDegenerate(String text)`

The edge report generator can emit degenerate output — summaries that
are mostly punctuation/ellipsis with few real words. Showing it as text
reads as corruption, not signal, so it's treated as unavailable.

### `_report(BuildContext context)`

### `build(BuildContext context)`
