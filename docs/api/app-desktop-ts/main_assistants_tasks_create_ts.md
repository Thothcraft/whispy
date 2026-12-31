# `create.ts`

<small>`main/assistants/tasks/create.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/assistants/tasks/create.ts)</small>

## type `TaskExtractionContext =`

## class `HttpError extends Error`

### `constructor(readonly status: number)`

## type `BackendActionItem =`

## Functions

### `contextOf(task: ExtractedTask)`

Pull the context strings off the parsed task (their canonical home).

### `errName(e: unknown)`

### `toEpochMs(iso: string | null | undefined)`

### `broadcastTasksChanged()`

### `parseDueDate(inferredDeadline: string | null)`

### `firstTag(tags: string[])`

### `mapPromotedTask(item: BackendActionItem, now: number)`
