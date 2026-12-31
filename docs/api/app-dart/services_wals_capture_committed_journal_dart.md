# `capture_committed_journal.dart`

<small>`services/wals/capture_committed_journal.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/capture_committed_journal.dart)</small>

## class `CaptureCommittedJournal`

Owner-scoped, durable receipts. Corrupt/missing proof never releases audio.
Each event is retained; union coverage cannot count overlaps twice.

### `_read(String owner)`

### `record(String owner, CaptureCommittedEvent event)`

### `covers(String owner, Wal wal)`
