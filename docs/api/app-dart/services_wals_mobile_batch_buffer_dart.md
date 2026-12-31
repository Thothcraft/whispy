# `mobile_batch_buffer.dart`

<small>`services/wals/mobile_batch_buffer.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/mobile_batch_buffer.dart)</small>

## class `MobileBatchBuffer`

A recoverable append journal in the EXISTING WAL wire format. All captured
frames, including silence, are written before routing can suppress live send.
A sidecar precedes the first write; restart scans it even if the WAL index
update was interrupted. Sealed files use the normal sync/retry/job pipeline.

### `initialize()`

### `_checkpointJournal()`

### `seal()`

### `close()`

### `recover(Directory directory, List<Wal> indexed)`

Recover only unindexed journals. Never resurrect a completed/indexed WAL
or cross ownership: the existing loader subsequently partitions by uid.
