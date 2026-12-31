# `activity_timeline_page.dart`

<small>`thoth/pages/activity_timeline_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/thoth/pages/activity_timeline_page.dart)</small>

## enum `TimelineFilter`

## class `TimelineEvent`

## class `ActivityTimelinePage extends StatefulWidget`

## class `_ActivityTimelinePageState extends State<ActivityTimelinePage>`

### `initState()`

### `_load()`

### `setState(()`

### `_setWindow(int seconds)`

### `_applyThreshold(double db)`

### `build(BuildContext context)`

### `_graphCard()`

## class `_LegendDot extends StatelessWidget`

### `build(BuildContext context)`

## class `_ActivityChart extends StatefulWidget`

Interactive time graph: room SNR vs a draggable occupied threshold on top,
audio / wearable / digital activity lanes below — one shared time axis.

## class `_ActivityChartState extends State<_ActivityChart>`

### `_yToDb(double y)`

### `_dragStart(DragStartDetails d)`

### `_dragUpdate(DragUpdateDetails d)`

### `_dragEnd(DragEndDetails d)`

### `build(BuildContext context)`

## class `_ChartPainter extends CustomPainter`

### `_timeGrid(Canvas c, Size s)`

### `_snrArea(Canvas c, Size s)`

### `_thresholdLine(Canvas c, Size s)`

### `_spans(Canvas c, Size s, int lane, List<(double, double, Color)> spans)`

### `_digitalDots(Canvas c, Size s, int lane)`

### `paint(Canvas canvas, Size size)`

## class `_EventRow extends StatelessWidget`

### `build(BuildContext context)`

## Functions

### `_kindColor(String kind) => switch (kind)`

### `roomPredictionEvents(List<dynamic> predictions, Map<String, String> zoneNames)`

Collapse Room1's per-tick predictions to label changes per task.

### `_dayLabel(DateTime d)`

### `_deviceIcon(String device) => switch (device)`
