# `kgWriteQueue.test.ts`

<small>`main/ipc/kgWriteQueue.test.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/ipc/kgWriteQueue.test.ts)</small>

## class `MockWorker`

### `on(event: string, fn: unknown)`

### `postMessage(msg: unknown)`

### `terminate()`

### `emitDone(ms = 1)`

Simulate the worker posting { type:'done' }

### `emitWorkerError(message: string)`

Simulate the worker posting { type:'error' }

### `emitCrash(err: Error)`

Simulate the worker thread crashing (Worker 'error' event)

### `emitExit(code = 1)`

Simulate the worker thread exiting (Worker 'exit' event)

## Functions

### `makeGraph(label: string, nodeCount = 1)`
