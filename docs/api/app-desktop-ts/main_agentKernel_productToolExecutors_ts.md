# `productToolExecutors.ts`

<small>`main/agentKernel/productToolExecutors.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/agentKernel/productToolExecutors.ts)</small>

## interface `SemanticSearchDeps`

## interface `SearchTasksDeps`

## interface `TaskReadDeps`

## interface `TaskCreateDeps`

## interface `TaskMutateDeps`

## type `TaskIdLookup =`

## interface `ExecuteSqlDeps`

## interface `BackendGoal`

## interface `WorkContextDeps`

## interface `DailyRecapDeps`

## interface `SaveKnowledgeGraphDeps`

## Functions

### `stringArg(input: Record<string, unknown>, key: string)`

Read a string arg, trimmed; '' when missing/blank.

### `intArg(value: unknown)`

Mac `intArgument` — accepts Int, Double, or numeric String (ChatToolExecutor:1088).

### `parseIsoDate(value: unknown, paramName: string)`

### `aborted(ctx: ProductToolContext)`

True when the caller (relay socket) already went away.

### `formatDate(ts: number)`

### `bindSemanticSearchDeps(deps?: Partial<SemanticSearchDeps>)`

### `emptySemanticSearchMessage(query: string, days: number, appFilter: string | null)`

### `searchResultTaskId(r: TaskSearchResult)`

### `bindTaskReadDeps(deps?: Partial<TaskReadDeps>)`

### `formatTaskLine(index: number, r: ActionItemRecord)`

### `realResolveTask(id: string)`

### `bindTaskMutateDeps(deps?: Partial<TaskMutateDeps>)`

### `unsyncedError(task: ActionItemRecord)`

### `clampInt(value: unknown, def: number, min: number, max: number)`

Clamp an int arg into [min, max] with a default.

### `bindBackendCaller(caller?: BackendToolCaller)`

### `bindBackendJsonCaller(caller?: BackendJsonCaller)`

### `formatGoalLine(index: number, g: BackendGoal)`

### `bindWorkContextDeps(deps?: Partial<WorkContextDeps>)`

### `hhmm(ts: number)`

### `normalizeWindow(title: string)`

### `buildTimeline(frames: RewindFrame[])`

### `bindWorkContextProd()`

### `bindDailyRecapDeps(deps?: Partial<DailyRecapDeps>)`

### `bindDailyRecapProd()`
