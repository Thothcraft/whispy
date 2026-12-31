# `piMono.ts`

<small>`main/codingAgent/piMono.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/codingAgent/piMono.ts)</small>

## interface `HarnessConfig`

Configuration for creating the pi-mono harness adapter.

## interface `SessionOpts`

## interface `PromptResult`

## interface `WarmupSessionConfig`

## enum `HarnessFeature`

Features a harness may or may not support (parity with macOS HarnessFeature).

## type `PiMonoConfig = HarnessConfig &`

## interface `PiMonoAdapterOptions`

## interface `PiRpcCommand`

## interface `PiRpcEvent`

## interface `PiMonoRelayContext`

## interface `PiAssistantMessageEvent`

## interface `PiAssistantMessage`

## interface `PiContentBlock`

## interface `PiToolCall`

## interface `PiUsage`

## class `PiMonoAdapter`

### `start()`

### `revokeAndStop()`

### `stop()`

### `createSession(opts: SessionOpts)`

### `setExecutionRole(role: 'coordinator' | 'leaf')`

### `abort(sessionId: string)`

### `clearRelayContextForAttempt(attemptId: string)`

### `setModel(sessionId: string, model: string)`

### `warmup(cwd: string, sessions: WarmupSessionConfig[])`

### `invalidateSession(sessionKey: string)`

### `resolveToolRelay(sessionId: string)`

### `hasSession(sessionId: string)`

### `setSystemPrompt(systemPrompt: string | undefined)`

### `updateAuthToken(token: string)`

### `updateByokEnv(env: Record<string, string>)`

### `resetConversation()`

### `executePendingRestart()`

### `supportsFeature(feature: HarnessFeature)`

## class `PiMonoRuntimeAdapter implements RuntimeAdapter`

### `constructor(harness: PiMonoAdapter)`

### `start()`

### `stop()`

### `openBinding(input: OpenBindingInput)`

### `resumeBinding(input: ResumeBindingInput)`

### `cancelAttempt(context: CancelAttemptContext)`

### `closeBinding(binding: AdapterBindingHandle)`

## Functions

### `requiredAgentControlFailure(toolName: string, output: string)`

### `mapModel(model: string)`
