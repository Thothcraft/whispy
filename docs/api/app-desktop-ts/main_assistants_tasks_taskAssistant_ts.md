# `taskAssistant.ts`

<small>`main/assistants/tasks/taskAssistant.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/assistants/tasks/taskAssistant.ts)</small>

## class `TaskAssistant implements ProactiveAssistant`

### `isEnabled()`

### `shouldAnalyze(_frameNumber: number, timeSinceLastAnalysisMs: number)`

### `analyze(frame: RewindFrame)`

### `handleResult()`

### `stop()`

### `analyzeNowForDev(frame: RewindFrame)`

## Functions

### `isTaskExcluded(app: string, excludedApps: readonly string[])`

### `formatToday(d: Date = new Date())`

"yyyy-MM-dd (EEEE)" — Mac's `todayStr` format fed to buildUserPrompt.
