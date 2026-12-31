# `live_wal_receipt.dart`

<small>`services/wals/live_wal_receipt.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/services/wals/live_wal_receipt.dart)</small>

## enum `LiveWalWithheld`

## class `LiveWalReceipt`

### `_receiptBasename(String entryPath)`

Staging files and retired receipts never count toward replay work.

### `uniqueName(String basename, String id)`

Keep the existing field positions for record-WAL handoff and the
trailing timestamp for sync admission. Both timestamps come from the
same original name, including fractional capture evidence.

### `_checkedDirectory(Directory directory)`

### `prepare(File audio, Wal wal, String id, List<int> bytes)`

### `_binding(String name, Object? row)`

### `bindings(Object? rows)`

### `_matchesAudio(File audio, int length, String expectedDigest)`

### `_matchesPurgeAudio(File audio, int length, String digest)`

### `matchesPendingPurge(File audio, Wal wal, File primary, File backup)`

A failed index commit can leave a disk WAL in memory. A memory row does
not waive the receipt proof needed to purge that still-unindexed file.

### `_indexedBasenames(File primary, File backup)`

### `_readIndexBindings(File file)`

### `_flushBackupCopy(File file)`

### `retireCommitted(File primaryFile, File backupFile)`

Run only after both restart index generations have durably committed the
matching record. Best effort: a later startup can try again.

### `retireForSharedDeletion(File audio, Wal wal)`

A shared file remains on disk after a row is deleted. First retire the
matching receipt's replay authority so it cannot recreate that row.

### `retireAfterFileDeletion(File audio, Wal wal)`

Physical bytes have already been deleted. Never remove a mismatched
receipt: a different transaction may still need that reservation.
