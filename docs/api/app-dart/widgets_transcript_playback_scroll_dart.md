# `transcript_playback_scroll.dart`

<small>`widgets/transcript_playback_scroll.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/widgets/transcript_playback_scroll.dart)</small>

## extension `_TranscriptPlaybackScrolling on _TranscriptWidgetState`

### `_viewportTopOf(RenderBox row)`

### `_listSlivers()`

### `visit(RenderObject object)`

### `_followPlaybackTarget()`

Scrolls the playback follow target into the top third. Triggered only on a
new target id or a new explicit request — never on position ticks.

### `_onUserScroll(UserScrollNotification notification)`

### `_onScrollStart(ScrollStartNotification notification)`

### `_onScrollUpdate(ScrollUpdateNotification notification)`

### `_onScrollNotification(ScrollNotification notification)`

### `_onScrollMetrics(ScrollMetricsNotification notification)`

### `_locateDirection(int segmentIndex)`

Direction toward [segmentIndex] measured from the rows the list has
actually built: -1 up, +1 down, 0 once the target is inside the built
range. No height estimate is involved.

### `_noteUserGesture()`

The reader's intent: called once per drag, and again with the top
visible segment as it changes. UserScroll/ScrollUpdate carry dragDetails
only for real gestures, so programmatic scrolls never reach this.

### `_userGestureEnded()`

### `_reportTopVisibleSegment()`

The topmost partially-visible segment — the smallest top that still
intersects the viewport. Heading, leading items and the spacing rows are
not segments; the last line at the viewport's bottom edge still counts.
