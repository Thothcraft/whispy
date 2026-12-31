# `auto_sync_page.dart`

<small>`pages/conversations/auto_sync_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversations/auto_sync_page.dart)</small>

## class `AutoSyncPage extends StatefulWidget`

## class `_AutoSyncPageState extends State<AutoSyncPage>`

### `initState()`

### `build(BuildContext context)`

### `_buildOverallStatusCard(SyncProvider p, SyncState s)`

Every amount on this card is audio length. File, upload-part and server-job
counts used to leak through ("Processing 0/5914"); they are in Sync details now.

### `startSync()`

### `_cardLink(String label, VoidCallback onTap)`

### `_buildErrorCard(SyncState syncState, SyncProvider syncProvider)`

### `_buildStorageSettings(UserProvider userProvider, SyncProvider syncProvider)`

### `_buildFilterChips(int toSyncSeconds)`

### `chip(WalDisplayFilter f, String label)`

### `_buildWalListSliver(SyncProvider syncProvider, List<RecordingBlock> blocks)`

Sliver-based list, one card per day under a day label. SliverList.builder
mounts only the rows near the viewport, so a filter with thousands of
items never instantiates thousands of Dismissibles in one frame.

The card look is drawn per row: a day's first row gets rounded top
corners, its last rounded bottom corners, with dividers between.

### `_dayItems(List<RecordingBlock> blocks)`

Flattens newest-first recordings into day labels and rows.

### `_blockRow(RecordingBlock block)`

### `_blockTrailing(RecordingBlock block, WalSyncDisplayState state)`

The row's one action, for the whole recording: Try again re-sends the files that can still
go, Delete removes a recording nothing can move forward. Mixed or healthy blocks open.

### `_showBlockFiles(RecordingBlock block)`

The files behind one recording, each with its own row, detail page and actions.

### `_shareRecording(SyncProvider sync, List<Wal> wals)`

The whole recording as one audio file, instead of one share per short file.

### `_rowDownloadFraction(Wal wal)`

Bar fraction for the recording that is actually leaving the device.
Phone-local "Waiting to sync" rows stay null so they do not grow a bar.
Percent and speed are not returned here; those stay on the status card.

### `_rowTrailing(Wal wal, WalSyncDisplayState state)`

### `_isUnsyncableState(Wal wal)`

Confirmed audio/window verdicts no upload can resolve, plus the
deterministic too-large refusal. Spent budgets and other request
refusals deliberately remain outside this set: they keep Retry.

### `_confirmDeleteWals(List<Wal> wals)`

### `_deleteWalsVerified(SyncProvider provider, List<Wal> wals)`

### `_showInfoSheet(BuildContext context)`

### `_syncFlowStep(int n, String title, String desc)`

### `_showManageStorageSheet(BuildContext context, SyncProvider provider)`

### `_confirmCancel(BuildContext context, SyncProvider syncProvider)`

## class `_ManageStorageSheet extends StatelessWidget`

### `build(BuildContext context)`

## class `_AutoRemoveRow extends StatefulWidget`

The auto-remove preference, surfaced beside the clear actions it governs so
the two ways of reclaiming synced-copy space read as one set. Persists
through [SharedPreferencesUtil.autoRemoveSyncedCopies]; both this sheet and
the Offline Sync settings page write the same key, and each rereads it on
build so neither can drift from the stored value. The row holds the tapped
value itself: the sheet around it is stateless and does not rebuild when
only the switch flips, so without local state the knob would snap back
while the stored preference had already changed.

## class `_AutoRemoveRowState extends State<_AutoRemoveRow>`

### `build(BuildContext context)`

## class `_StorageRow extends StatelessWidget`

### `build(BuildContext context)`

## class `_DayLabel extends _DayItem`

## class `_DayRow extends _DayItem`

## Functions

### `thenRefresh(Future<void> Function() clear)`
