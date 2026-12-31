# `review_reading_moment.dart`

<small>`widgets/review_reading_moment.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/widgets/review_reading_moment.dart)</small>

## class `ReviewReadingMoment extends StatefulWidget`

Admits a review request after a user has had time to read a surface.

This widget only measures local UI state. It does not know how often a
user has been prompted or call the platform review API. Callers should do
those checks in [onFinishedReading], using the supplied validator again at
the last possible moment.

## class `_ReviewReadingMomentState extends State<ReviewReadingMoment> with WidgetsBindingObserver`

### `initState()`

### `didChangeDependencies()`

### `didUpdateWidget(covariant ReviewReadingMoment oldWidget)`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `didChangeMetrics()`

### `dispose()`

### `_watchRoute(ModalRoute<dynamic>? route)`

### `_stopRouteWatching()`

### `_onRouteTransition()`

### `_readKeyboardIsOpen()`

### `_routeTransitionIsSettled()`

### `_updateRouteEligibility()`

### `_visibleAndEnabled()`

### `_contentCanFinish()`

### `_isStillAppropriateFor(int generation)`

### `_syncTimers()`

### `_startReading()`

### `_onReadingTimer()`

### `_pauseReading()`

### `_startBottomIdle()`

### `_onBottomIdleTimer()`

### `_resetBottomIdle()`

### `_cancelTimers()`

### `_resetReadingProgress()`

### `_resetForNewContent()`

### `_scheduleEngagementCheck()`

### `_maybeFinish()`

### `_handleScrollNotification(ScrollNotification notification)`

### `_handleMetricsNotification(ScrollMetricsNotification notification)`

### `_updateMetrics(ScrollMetrics metrics)`

### `build(BuildContext context)`
