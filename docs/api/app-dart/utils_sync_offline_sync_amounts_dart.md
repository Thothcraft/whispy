# `offline_sync_amounts.dart`

<small>`utils/sync/offline_sync_amounts.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/sync/offline_sync_amounts.dart)</small>

## class `SyncPipelineAmounts`

Where unsynced audio is sitting right now. Drives the Sync details sheet.

## enum `SyncStep`

The three steps of a sync, in order. The status card draws one bar segment
per step, so progress fills left to right and never restarts at 0%.

## class `SyncStepProgress`

Progress of the active step, in seconds of audio.

## class `SyncRunTracker`

Remembers what an active sync set out to move, so its numbers hold still.

Totals are taken when a run or a step is first seen: a recording that
finishes uploading leaves the "waiting on this phone" set, and a live total
would shrink under the bar instead of the bar filling. Upload progress is
the seconds of that snapshot now uploaded, so a 40 min recording weighs
more than an 18 s one; the device reports only a byte fraction for its
drain, which is applied to the snapshot's seconds.

### `_stepOf(SyncPhase phase) => switch (phase)`

## Functions

### `logImplausibleRecordingStart(String source, String id, int epochSeconds)`

Logs that a display surface dropped an implausible recording time, once per
source per session — the "device clock was never set" diagnostic outlives the
screen that first noticed it.

### `walIsSyncable(Wal wal) => switch (wal.syncDisplayState)`

Recordings that will still move forward on their own or with a tap. Terminal
states (too old, unreadable, refused) are excluded: they need the user, not time.
