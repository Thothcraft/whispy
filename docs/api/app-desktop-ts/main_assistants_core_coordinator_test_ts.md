# `coordinator.test.ts`

<small>`main/assistants/core/coordinator.test.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/assistants/core/coordinator.test.ts)</small>

## class `TestAssistant implements ProactiveAssistant`

The trivial no-op assistant: records what the framework handed it.

### `constructor(identifier = 'test')`

### `hangUntilReleased()`

Make analyze() hang; the returned function lets it finish.

### `isEnabled()`

### `shouldAnalyze(frameNumber: number, since: number)`

### `needsFrameDuringDelay()`

### `analyze(f: RewindFrame)`

### `handleResult(result: Record<string, unknown>, _sendEvent: SendEvent)`

### `onContextSwitch(departing: RewindFrame | null, app: string, title: string)`

### `clearPendingWork()`

### `stop()`

## Functions

### `offerFrame(c: AssistantCoordinator, id: number)`

### `run(useGate: boolean)`
