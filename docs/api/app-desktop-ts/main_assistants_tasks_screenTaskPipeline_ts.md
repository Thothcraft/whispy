# `screenTaskPipeline.ts`

<small>`main/assistants/tasks/screenTaskPipeline.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/assistants/tasks/screenTaskPipeline.ts)</small>

## type `ScreenTaskGateResult =`

## type `ScreenTaskPipelineResult =`

## type `GateRequest =`

## type `PipelineParams =`

## type `ScreenTaskPipelineDeps =`

## class `ScreenTaskGateDeniedError extends Error`

### `constructor(readonly status: number)`

## class `ScreenTaskGateInvalidResponseError extends Error`

### `constructor()`

## class `ScreenTaskGatewayHttpError extends Error`

### `constructor(readonly status: number)`

## Functions

### `isRecord(value: unknown)`

### `parseGate(value: unknown)`

### `taskTokens(text: string)`

### `selectRelatedTasks(results: TaskSearchResult[], query: string)`

### `relatedTaskPrompt(task: TaskSearchResult)`

### `isIsoDate(value: string)`

### `extractCandidateText(value: unknown)`
