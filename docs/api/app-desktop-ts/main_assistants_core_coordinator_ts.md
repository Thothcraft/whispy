# `coordinator.ts`

<small>`main/assistants/core/coordinator.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/assistants/core/coordinator.ts)</small>

## interface `ProactiveAssistant`

## type `CoordinatorDeps =`

## class `AssistantCoordinator`

### `register(assistant: ProactiveAssistant)`

### `setEventCallback(cb: SendEvent | null)`

### `intervalMs()`

Current tick interval — Mac's `effectiveCaptureInterval`.

### `isRunning()`

### `start()`

### `stop()`

Stop the loop. Does not stop the assistants themselves (see `stopAll`).

### `stopAll()`

### `tick()`

## Functions

### `defaultDeps()`

### `hookSettingsChanges()`

### `hookPowerChanges(coordinator: AssistantCoordinator)`
