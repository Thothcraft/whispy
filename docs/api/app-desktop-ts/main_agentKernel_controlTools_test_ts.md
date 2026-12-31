# `controlTools.test.ts`

<small>`main/agentKernel/controlTools.test.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/agentKernel/controlTools.test.ts)</small>

## type `ToolEnvelope =`

## Functions

### `newKernel()`

### `coordinatorContext(kernel: AgentRuntimeKernel)`

A trusted coordinator context — the app's own UI.

### `leafContext(kernel: AgentRuntimeKernel)`

A leaf worker: a background/delegated agent. Never trusted user control.

### `untrustedCoordinatorContext(kernel: AgentRuntimeKernel)`

A model-facing coordinator (e.g. a future tool loop): NOT trusted user control.

### `piMonoFake(onBuild: () => void)`

### `start()`

### `stop()`

### `openBinding(input)`

### `resumeBinding(input)`

### `executeAttempt(context)`

### `cancelAttempt()`

### `newKernelWithPiMonoSpy()`

### `fakeAdapter(adapterId: 'acp' | 'pi-mono')`

### `newKernelWithAdapters()`

### `acpAdapter()`

### `newAcpKernel(databasePath: string)`

### `pillRunId(pill: Record<string, unknown>)`
