# `kernel.test.ts`

<small>`main/agentKernel/kernel.test.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/agentKernel/kernel.test.ts)</small>

## interface `FakeAdapterOptions`

## interface `FakeAdapter extends RuntimeAdapter`

## Functions

### `capabilitiesFor(options: FakeAdapterOptions)`

### `start()`

### `stop()`

### `openBinding(input: OpenBindingInput)`

### `resumeBinding(input: ResumeBindingInput)`

### `cancelAttempt(context: CancelAttemptContext)`

### `newStoreDir()`

A fresh temp dir; reopen the same dir to simulate a process restart.

### `openStoreAt(dir: string)`

### `newStore()`

### `parentRun(kernel: AgentRuntimeKernel)`

Run a coordinator turn and return its run id, to delegate from.

### `waitFor(predicate: () => boolean, attempts = 200)`

Poll a synchronous predicate without wall-clock sleeps in the test body.
