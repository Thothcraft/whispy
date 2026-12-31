# `activity_page.dart`

<small>`pages/activity/activity_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/activity/activity_page.dart)</small>

## class `ActivityPage extends StatefulWidget`

What Omi did for the user, newest first: daily recaps and the changes it made on its own, each
with a way back to the full record. Questions stay in Review; this page asks for nothing.

Opening or leaving the page marks everything seen. A dot marks what arrived since the last visit,
and only for the delight items that light Home's bell.

Work that could not finish sits above the feed in a Needs attention section; showing it marks it
seen on every device.

## class `_RecapItem extends _ActivityItem`

## class `_ChangeItem extends _ActivityItem`

## class `_ActivityPageState extends State<ActivityPage> with WidgetsBindingObserver`

### `_scheduleDayRollover()`

### `_onCaptureAttentionChanged()`

Rebuild when capture attention arrives or leaves: an empty feed otherwise
commits the build to the empty-state branch, where nothing listens to the
monitor, and a capture problem that begins while the reader stays on the
page would light the bell without ever showing its row.

### `initState()`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `dispose()`

### `_refresh()`

### `setState(()`

### `_rebuildItems()`

### `_openRecentChanges()`

Recent Changes can Undo or Redo in place and returns nothing: reload on return so the rows here
match what it changed.

### `_openRecap(DailySummary summary)`

The detail page pops `{deleted: true, summaryId}` when the recap is deleted there (and announces
it to Home's recap row itself): drop it here instead of leaving a ghost.

### `build(BuildContext context)`

## class `_DayHeader extends StatelessWidget`

### `build(BuildContext context)`

## class `_ActivityGroup extends StatelessWidget`

### `build(BuildContext context)`

## class `_ActivityRow extends StatelessWidget`

### `build(BuildContext context)`
