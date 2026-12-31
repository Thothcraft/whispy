# `db.ts`

<small>`main/ipc/db.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/ipc/db.ts)</small>

## type `LocalConversationRow =`

## type `IndexedAppRow =`

## type `LocalKGNodeRow =`

## type `FocusSessionRow =`

## Functions

### `timed(name: string, fn: () => T)`

### `dropIfMissingColumn(d: Database.Database, table: string, col: string)`

### `dbFilePath()`

### `backupsDir()`

### `noteCorruption(handle: Database.Database, err: unknown)`

### `armCorruptionTrip(handle: Database.Database)`

### `parseSegments(json: string | null)`

### `mapLocalConversation(row: LocalConversationRow)`

### `foldersDb()`

### `liveNotesDb()`

### `getReadonly()`

### `parseJsonArray(s: string | null)`

### `dropOrphanedEmbeddingsOn(d: Database.Database)`

### `escapeLikeTerm(term: string)`

### `insightStoreDb()`

### `voiceTurnDb()`

### `mapFocusSession(row: FocusSessionRow)`

### `taskStoreDb()`
