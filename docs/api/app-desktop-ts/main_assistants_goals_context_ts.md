# `context.ts`

<small>`main/assistants/goals/context.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/assistants/goals/context.ts)</small>

## type `GoalContextTask =`

One incomplete task the model may reference by id in `linked_task_ids`.

## type `RawGoal =`

A raw active goal from /v1/goals/all, before the active/completed split.

## type `GoalContextData =`

## type `GoalContextFetchers =`

The five source reads, injected so assembly is hermetic. Each fails open.

## Functions

### `authedJson(session: BackendSession, path: string)`

### `asArray(data: unknown, key: string)`

### `fmtNum(n: number)`

### `isProgressComplete(g: RawGoal)`
