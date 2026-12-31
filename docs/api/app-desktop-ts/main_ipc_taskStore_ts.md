# `taskStore.ts`

<small>`main/ipc/taskStore.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/ipc/taskStore.ts)</small>

## interface `TaskStoreDb`

### `prepare(sql: string)`

## type `ActionItemRow =`

## Functions

### `parseTags(json: string | null)`

JSON string array → string[] (empty on null/invalid — never throws).

### `serializeTags(tags: string[] | undefined)`

string[] → JSON string, or null when empty (matches Mac's nil tagsJson).

### `mapAction(r: ActionItemRow)`

### `mapStaged(r: StagedTaskRow)`

### `tx(d: TaskStoreDb, fn: () => T)`

### `deleteByBackendIdOn(d: TaskStoreDb, table: TaskTable, backendId: string)`

### `actionInsertParams(input: ActionItemInput, backendSynced: boolean)`

Positional bind values for an action_items INSERT, honoring `backendSyncedOverride`.

### `getActionByIdOn(d: TaskStoreDb, id: number)`

### `sanitizeFtsQuery(query: string)`

### `stagedInsertParams(input: StagedTaskInput, backendSynced: boolean)`

### `getStagedByIdRow(d: TaskStoreDb, id: number)`
