# `daily_summaries_list.dart`

<small>`pages/conversations/widgets/daily_summaries_list.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversations/widgets/daily_summaries_list.dart)</small>

## class `DailySummariesList extends StatefulWidget`

The list of daily recaps (a sliver), shown by `DailyRecapsPage`.

Its first load, a failed load (with Try Again) and an empty answer each have one state
(docs/ux-contract.md §13). The page's pull-to-refresh calls [DailySummariesListState.refresh].

## class `DailySummariesListState extends State<DailySummariesList>`

### `initState()`

### `setState(()`

### `_loadMore()`

### `_retryLoadMore()`

### `_openSummary(DailySummary summary)`

### `_handleSwipeDelete(DailySummary summary)`

Optimistic swipe-to-delete handler. Removes from the in-memory list
before the API completes; on failure we restore the row + toast.

### `build(BuildContext context)`

### `_buildLoadingShimmer()`

### `_statsLabel(DailySummary summary)`

"5 conversations · 3 tasks": every count says what it counts (hub audit #20).

### `_buildSummaryCard(DailySummary summary)`

## Functions

### `parseRecapDate(String value)`

Parses a recap's `YYYY-MM-DD` day. Null when malformed.

### `recapDateLabel(BuildContext context, String value)`

A recap's day as a group header ("Today", "Yesterday", "Wed, Sep 23"), in the reader's locale.
