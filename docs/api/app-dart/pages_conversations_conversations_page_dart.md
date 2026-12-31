# `conversations_page.dart`

<small>`pages/conversations/conversations_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversations/conversations_page.dart)</small>

## enum `_ConversationListRowKind`

## class `ConversationsPage extends StatefulWidget`

Home: the live capture row, the Daily Recaps row (when on), then every conversation, newest first, loading
more as it scrolls. Search, folders, starred and places live in the search overlay the header's
search button opens, so this list is never filtered in place.

## Functions

### `_conversationDateRangeLabel(BuildContext context, DateTime start, DateTime? end)`

### `_pinFirstInDay(List<_ConversationListRow> rows, String id)`

[rows] with conversation [id] moved to the top of its day, right under the day's header: the
conversation in progress leads its day even when a later call or import started after it.

### `_lockedRunAt(List<_ConversationListRow> rows, int index)`

For a locked conversation row in a run of two or more consecutive locked rows (one day): the
whole run when [index] starts it, an empty list when an earlier row already drew it, and null
for any other row, which draws itself.

### `_prefetchCards()`

### `_syncV3Watch()`

### `_stopV3Quick()`

### `_afterLegacyAnswer()`

The switch answered "not v3" after Home started: start the episode reads it held back.

### `_releaseHomeLayout()`

### `_onHomeProviderChanged()`

### `didChangeDependencies()`

### `didChangeAppLifecycleState(AppLifecycleState state)`

### `_scheduleDayRollover()`

### `_onPendingWorkChanged()`

### `initState()`

### `_scheduleDeferred(Future<void> Function() operation)`

### `_settleInitialOverlay(Future<bool> first, Future<bool> Function() retry)`

Retry failed history before publishing source rows; persistent failure keeps
the last cached projection after a short deadline. All timers leave with Home.

### `finish()`

### `attempt(Future<bool> read, int retries)`

### `_requestMoreIfNeeded(ConversationProvider provider)`

### `scrollToTop()`

### `dispose()`

### `_nonDiscardedConversationCount(ConversationProvider provider)`

### `_hasActiveFilter(ConversationProvider provider)`

### `_buildLoadingShimmer()`

### `_buildLoadMoreShimmer()`

### `build(BuildContext context)`
