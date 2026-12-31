# `sync_page.dart`

<small>`pages/conversations/sync_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversations/sync_page.dart)</small>

## class `WalListItem extends StatelessWidget`

### `_calcProgress(Wal wal)`

### `_sourceLabel(BuildContext context)`

### `_trailing(BuildContext context, SyncProvider syncProvider, bool hasError)`

### `build(BuildContext context)`

### `TooOldRecordingHelp(onDownload: ()`

## class `SyncPage extends StatefulWidget`

## class `_SyncPageState extends State<SyncPage>`

### `initState()`

### `_buildConversationsCreatedCard(SyncProvider syncProvider)`

### `_buildSettingsCard()`

### `routeToPage(context, const LocalStoragePage()).then((_) => setState(()`

### `_showCancelSyncDialog(BuildContext context, SyncProvider provider)`

### `_showManageStorageSheet(BuildContext context, SyncProvider provider)`

### `_handleSyncWals(BuildContext context, SyncProvider syncProvider)`

### `_formatErrorMessage(BuildContext context, String errorMessage)`

### `_showSdCardWarningDialog(BuildContext context, SyncProvider syncProvider, int sdCardCount)`

### `_buildProcessCard(SyncProvider syncProvider)`

### `_progressLine(SyncStepProgress? step, String? speedStr)`

Audio moved so far in this step, plus [speedStr] while the device drains.

### `_buildSyncErrorCard(SyncProvider syncProvider)`

### `_buildStatusChips(SyncProvider syncProvider)`

### `chip(WalStatusFilter filter, String label, int count)`

### `_buildEmptyFilterState(BuildContext context, WalStatusFilter filter)`

### `_buildPendingList(List<Wal> pendingWals)`

### `addSection(String label, FaIconData icon, Color color, List<Wal> wals)`

### `_buildEmptyState(BuildContext context)`

### `build(BuildContext context)`

## class `OptimizedWalsListWidget extends StatefulWidget`

Renders a (potentially very large) list of wals as a [SliverList.builder]
with sticky date-hour headers. The grouping/sort/flatten step is O(n log n);
caching it across rebuilds matters because [SyncProvider] fires
`notifyListeners()` many times per second during active sync. Without the
cache, every notification re-sorted and re-flattened the whole list (10–30ms
per rebuild at 50k items) even though the underlying data hadn't changed.

Invalidation strategy mirrors [SyncProvider.displaySortedWals]: a stamp
derived from the input list's identity and length detects fresh refreshes
(new list assigned by `refreshWals`) while ignoring in-place per-wal status
mutations that don't affect grouping (status flips don't change timerStart).

## class `_OptimizedWalsListWidgetState extends State<OptimizedWalsListWidget>`

### `_flatten()`

### `build(BuildContext context)`

## class `ListItem`

## class `DateHeaderItem extends ListItem`

## class `WalItem extends ListItem`

## class `_PendingListItem`

## Functions

### `_groupWalsByDate(List<Wal> sortedWals)`

Groups already-sorted wals (newest first) by year/month/day/hour bucket.
The caller is responsible for passing a sorted input — keeping the sort
outside this function lets [OptimizedWalsListWidget] do it exactly once
per data change instead of on every Consumer rebuild. Previously this
also mutated the input via `.sort()`; that was a hidden side-effect on
the provider's filtered list and is now removed.
