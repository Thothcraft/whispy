# `daily_summary_detail_page.dart`

<small>`pages/settings/daily_summary_detail_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/daily_summary_detail_page.dart)</small>

## class `DailySummaryDetailPage extends StatefulWidget`

## class `_DailySummaryDetailPageState extends State<DailySummaryDetailPage> with SingleTickerProviderStateMixin`

### `initState()`

### `dispose()`

### `_loadSummary()`

### `setState(()`

### `build(BuildContext context)`

### `_shareSummary()`

### `_openConversation(String? conversationId)`

### `_deleteRecap()`

Pops the page with ``{deleted: true, summaryId}`` so the caller list
can optimistically remove the card without re-fetching.

### `_showActionsSheet()`

Bottom sheet menu opened by the SliverAppBar's 3-dot icon.

### `_regenerateRecap()`

Re-runs LLM generation server-side and overwrites the same doc in place.
Shows a blocking spinner because the call can take several seconds and
the user is staring at stale content until it returns.

### `_confirmDelete()`

### `_buildNotFound()`

### `_buildContent()`

### `_buildHeader(DailySummary summary)`

### `_buildOverviewCard(DailySummary summary)`

### `_buildStatsRow(DailySummary summary)`

### `_formatTimeTo12Hour(String? timeStr)`

### `_buildLocationsMap(DailySummary summary)`

### `_buildHighlightsSection(DailySummary summary)`

### `_buildActionItemsSection(DailySummary summary)`

### `_buildActionItemRow(ActionItemSummary item)`

### `_buildUnresolvedQuestionsSection(DailySummary summary)`

### `_buildDecisionsMadeSection(DailySummary summary)`

### `_buildMemoriesLearnedSection(DailySummary summary)`

The same review rows the day-summary chat card shows, so a verdict cast
in either place lands on the same memory. Placed before the LLM-prose
learnings, which stay exactly as they were.

### `_buildKnowledgeNuggetsSection(DailySummary summary)`

### `_loadBackground(DailySummary summary)`

### `_buildBackgroundSection()`

### `_buildSectionTitle(String title)`

### `_buildTimelineItem(TimelineLocation location, int index)`

## Functions

### `showDeleteRecapConfirmDialog(BuildContext context)`

Platform-aware "Delete this recap?" confirm. Returns ``true`` when the
user taps the destructive action. Lifted to a free function so the list
page's swipe handler can fire the same dialog without instantiating the
detail page state.
Confirms deleting a daily recap. A recap cannot be restored, so this always asks.
