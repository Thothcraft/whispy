# `capture_committed_custody.dart`

<small>`services/wals/capture_committed_custody.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/capture_committed_custody.dart)</small>

## extension `CaptureCommittedCustody on LocalWalSyncImpl`

### `recordCaptureCommitted(CaptureCommittedEvent event)`

Receipts are serialized with WAL buffer changes and durably recorded even in shadow.

### `_enqueueBuffer(()`

### `_revertCaptureCommits(List<Wal> released, int generation)`

### `_applyCaptureCommits(int generation, List<Wal> released)`
