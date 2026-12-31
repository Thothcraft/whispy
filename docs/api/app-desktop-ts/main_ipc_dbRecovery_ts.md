# `dbRecovery.ts`

<small>`main/ipc/dbRecovery.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/ipc/dbRecovery.ts)</small>

## interface `RecoveryStatement`

## interface `RecoveryDb`

## interface `RecoveryDriver`

## type `SalvageResult =`

## type `MasterRow =`

## type `ScanResult =`

## type `TableProbe =`

## type `RecoveryHooks =`

## Functions

### `stamp(now: Date)`

### `forceRename(from: string, to: string, attempts = 10)`

rename(), tolerating the same transient Windows EBUSY that forceRemove() does.

### `isVirtual(sql: string)`

### `quote(id: string)`

### `readMaster(src: RecoveryDb)`

### `columnsOf(db: RecoveryDb, table: string)`

Column names of `table` as created in the destination DB.

### `copyTable(src: RecoveryDb, dest: RecoveryDb, table: string)`

Copy every readable row of one table into the destination.

### `readMeta(db: RecoveryDb, key: string)`

### `writeMeta(db: RecoveryDb, key: string, value: string)`

### `clearSuspicion(db: RecoveryDb)`

### `repairAttempts(db: RecoveryDb)`

### `stageCopy(file: string, staging: string)`

### `closeQuietly(db: RecoveryDb | null)`

### `sleep(ms: number)`

### `forceRemove(file: string, attempts = 10)`

### `stashSidecars(file: string, tag: string)`

### `parkStash(stashed: string[], archivePath: string)`

### `archiveSidecars(file: string, archivePath: string)`

### `discardStash(stashed: string[])`

### `adoptInterruptedSalvage(file: string, log: (m: string) => void)`

### `openChecked(file: string, driver: RecoveryDriver)`
