# `wal_sync_upload.dart`

<small>`utils/wal_sync_upload.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/wal_sync_upload.dart)</small>

## Functions

### `isFramedWalSyncFileName(String fileName)`

Whether [fileName] is a framed WAL container the offline sync pipeline
understands (length-prefixed opus/PCM frames in a `.bin`).

Issue #5363: the live path already sends opus; uploading a decoded `.wav`
costs ~16× bandwidth. PCM-framed bins are valid for some devices — WAV is not.

### `assertWalSyncFilesAreFramedBins(Iterable<String> fileNames)`

Rejects decoded WAV (and any other non-WAL name) before `custody upload`.
