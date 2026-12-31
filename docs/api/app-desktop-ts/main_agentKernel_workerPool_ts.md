# `workerPool.ts`

<small>`main/agentKernel/workerPool.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/agentKernel/workerPool.ts)</small>

## class `AdapterWorker`

### `constructor(workerId: string, adapter: RuntimeAdapter)`

### `canRun(binding?: AdapterBindingHandle)`

### `hasActiveBinding(bindingId: string)`

### `hasPinnedBinding(bindingId: string)`

### `releaseIdlePinnedBinding()`

### `pinBinding(binding: AdapterBindingHandle)`

### `replacePinnedBinding(replacesBindingId: string, binding: AdapterBindingHandle)`

### `reserve(attemptId: string, binding?: AdapterBindingHandle)`

## interface `WorkerLeaseOptions`

## interface `PendingWorkerLease`

## class `AdapterWorkerPool`

### `constructor(adapterFactory: AdapterFactory, maxWorkers = configuredMaxWorkers())`

### `releaseIdlePinnedBinding()`

### `protectPinnedBinding(bindingId: string | null | undefined)`

### `unprotectPinnedBinding(bindingId: string | null | undefined)`

### `acquire(binding?: AdapterBindingHandle)`
