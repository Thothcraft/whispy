# `on_the_way_page.dart`

<small>`pages/conversations/on_the_way_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/conversations/on_the_way_page.dart)</small>

## class `OnTheWayPage extends StatefulWidget`

Recordings on their way to becoming conversations, opened from the device's Catching up
tile. A line on how it gets there, then one row per local day with that day's totals and a
quiet status. Unconfirmed uploads have a separate details action.

## mixin `_PendingWorkListener <T extends StatefulWidget> on State<T>`

Listens to server work and reads the inventory.

### `initState()`

### `dispose()`

### `_onPendingWork()`

## class `_OnTheWayPageState extends State<OnTheWayPage> with _PendingWorkListener`

### `build(BuildContext context)`

### `_dayStatuses(List<_Day> days, List<_PendingItem> undated, AppLocalizations l)`

Uploads go oldest first (live capture aside), so the oldest day still waiting is Next and
the rest are Queued; a day moving now is Uploading, and a day whose audio has all landed is
awaiting the server. Attention and server-reported stages retain their actual labels.
Keyed by local midnight; null is the undated row.

### `classify(DateTime? day, List<_PendingItem> items)`

## class `_PendingWork`

What On the Way lists, split by whether a trustworthy day exists.

### `_syncingLabel(RecordingBlock block, AppLocalizations l)`

## class `_PendingItem`

### `_blockStart(RecordingBlock block)`

A recording block's start, or null when no device clock value in the block
is plausible: a never-set clock shows no time rather than a bogus one.

### `_serverStart(PendingWorkItem work)`

Server-reported work's start, or null when unreported or before the
plausibility floor (a device clock that was never set).

## class `_Day`

One local day of recordings, newest first.

## class `_DayRow extends StatelessWidget`

One day: its name, its totals underneath, and a quiet status. Sized like a settings row; at
large text the status moves under the totals so neither the day nor the status is cut.

### `build(BuildContext context)`

## Functions

### `_groupByDay(List<_PendingItem> items)`

Groups dated items by the local day they started on, newest day and newest row first. A
recording that runs past midnight stays on the day it started.

### `_totals(List<_PendingItem> items, AppLocalizations l)`

"9 recordings · 1h 12m"; just the count when no length is known yet (server work).
