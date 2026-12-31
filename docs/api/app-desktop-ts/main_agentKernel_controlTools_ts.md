# `controlTools.ts`

<small>`main/agentKernel/controlTools.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/agentKernel/controlTools.ts)</small>

## interface `AgentControlToolDefinition`

## interface `AgentControlToolContext`

## Functions

### `executionRoleAllowsToolName(role: AgentExecutionRole, name: string)`

### `defaultControlAdapterId(context: AgentControlToolContext)`

### `isManagedCloudAdapterId(adapterId: string)`

### `assertControlSpawnAdapterNotManagedCloud(adapterId: string)`

### `backgroundSpawnAuthority(context: AgentControlToolContext)`

### `assertCanonicalRunId(value: string, fieldName: string)`

### `controlToolOwnerId(context: AgentControlToolContext)`

### `stringifyToolResult(payload: Record<string, unknown>)`

### `serializeFloatingPillSnapshot(summary: Record<string, unknown>)`

### `serializeTaskAgentSnapshot(summary: Record<string, unknown>)`

### `serializeAwarenessSnapshot(snapshot: DesktopAwarenessSnapshot)`

### `serializeSession(session: AgentSession)`

### `serializeRun(run: AgentRun)`

### `serializeAttempt(attempt: RunAttempt)`

### `serializeBinding(binding: AdapterBinding)`

### `serializeEvent(event: AgentEvent)`

### `serializeDelegation(delegation: AgentDelegation)`

### `parseOptionalJsonObject(value: string | null)`

### `parseJsonObject(value: string)`
