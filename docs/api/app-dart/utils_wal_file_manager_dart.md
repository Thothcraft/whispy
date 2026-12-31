# `wal_file_manager.dart`

<small>`utils/wal_file_manager.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/utils/wal_file_manager.dart)</small>

## class `WalFileManager`

### `retireCommittedLiveWalReceipts() => _saveLock.withResource(()`

Only a startup read can retire receipts that both restart indexes
already cover. Use the index lock so neither file can change mid-proof.

### `matchesPendingLiveWalPurge(File audio, Wal wal) => _saveLock.withResource(()`

### `_loadWals()`

### `_loadIndexedWals()`

### `_loadIndex(File file)`

Null means the index is unusable; a partially valid index retains every
readable entry and archives the original bytes before writing the repair.

### `_quarantineIndex(File file, String reason)`

### `saveWals(List<Wal> wals)`

### `_encodeIndex(List<Wal> wals)`

### `offUiIsolate(()`

### `_recordWrite(File file)`

### `_createBackup()`

### `_loadFromBackup()`

Load WALs from backup file

### `migrateFromPreferences(List<Wal> prefsWals)`

### `clearAll()`

### `getFileInfo()`

### `migrateLegacyLimitlessFiles(List<Wal> existingWals)`

Migrate legacy Limitless pending files from SharedPreferences to the new WAL system.
This handles files that were saved under the old 'flash_page_pending_uploads' key.
The old implementation stored full absolute paths like '/path/to/docs/audio_limitless_...bin'
Returns the number of files migrated.

## class `_QueuedSave`
