# `toolRelayBridge.test.ts`

<small>`main/agentKernel/toolRelayBridge.test.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/agentKernel/toolRelayBridge.test.ts)</small>

## class `RelayClient`

### `constructor(pipePath: string)`

### `hello(token: string)`

### `writeFrame(frame: HostFrame)`

Write a fully-explicit frame (used for duplicate-callId and malformed tests).

### `writeRaw(line: string)`

### `resultForCallId(callId: string)`

### `waitForClose()`

### `destroy()`

## Functions

### `newKernel()`

### `insertSession(store: SqliteAgentStore, role: AgentExecutionRole)`

### `connect(pipePath: string, token: string)`
