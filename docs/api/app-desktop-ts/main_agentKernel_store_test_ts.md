# `store.test.ts`

<small>`main/agentKernel/store.test.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/agentKernel/store.test.ts)</small>

## class `NoIsTransactionDatabase`

### `constructor(_path: string)`

### `exec(sql: string)`

### `prepare(_sql: string)`

### `close()`

## class `BrokenDatabase`

### `constructor(_path: string)`

### `exec(_sql: string)`

### `prepare(_sql: string)`

### `close()`

## class `ProbeDatabase`

### `constructor(_path: string)`

### `exec(sql: string)`

### `prepare(_sql: string)`

### `close()`

## Functions

### `newDatabasePath()`

### `tableNames(store: SqliteAgentStore)`

### `makeDatabaseLookLikeV14(databasePath: string)`
