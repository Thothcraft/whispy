# `wal_discard.dart`

<small>`services/wals/wal_discard.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/wal_discard.dart)</small>

## extension `_WalDiscard on LocalWalSyncImpl`

Recordings the reader discarded (Undo on Home's recording bar). The live frames still in memory,
when they belong to the recording, and every WAL tagged with it go, in memory or on disk, so
offline sync can never turn the recording into a conversation. A WAL that is uploading at the
time is never picked again: once its upload settles the next sync pass deletes it, and if the
upload landed first, the server-side delete of the recording covers it.

### `_discardRecording(String recordingSessionId)`

### `_enqueueBuffer(()`

### `_isDiscardedRecording(Wal wal)`

### `_dropDiscardedWals(int generation)`

Deletes what a discard had to leave because it was uploading, once that upload has settled.

### `_deleteDiscardedWals(int generation)`
