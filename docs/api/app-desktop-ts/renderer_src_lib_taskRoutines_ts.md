# `taskRoutines.ts`

<small>`renderer/src/lib/taskRoutines.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/renderer/src/lib/taskRoutines.ts)</small>

## interface `RoutineAction`

## interface `RoutineMessage`

## interface `RoutineStep`

## interface `RoutineRun`

## interface `PendingApproval`

## interface `InternalRun`

## interface `DriveMoveArgs`

## Functions

### `notify()`

### `mutate(id: string, fn: (r: InternalRun) => void)`

### `post(id: string, msg: Omit<RoutineMessage, 'id' | 'ts'>)`

### `setStep(id: string, stepId: string, status: StepStatus, detail?: string)`

### `executeDriveMove(id: string, args: DriveMoveArgs, folder: string)`

### `finish(id: string, state: RoutineRun['state'])`

### `fmtBytes(n: number | undefined)`
