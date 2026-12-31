# `on_device_prepared_upload.dart`

<small>`services/wals/on_device_prepared_upload.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/on_device_prepared_upload.dart)</small>

## extension `PreparedSegmentCustody on LocalWalSyncImpl`

### `rejectDisabledPreparedUpload(Wal wal, int generation)`

### `persistPreparedSegmentUpload(Wal wal, Map<String, dynamic> snapshot, int generation)`

The ledger owns the outbox, just as it owns the source audio. Freeze the
exact transcript before any chunk can be acknowledged by the server.
