# `controlMcpBridge.test.ts`

<small>`main/agentKernel/controlMcpBridge.test.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/agentKernel/controlMcpBridge.test.ts)</small>

## type `ToolEnvelope =`

## class `BridgeClient`

### `constructor(pipePath: string)`

### `hello(token: string)`

### `list()`

### `sendRaw(line: string)`

Send a raw line (possibly malformed) and resolve on the next host frame or close.

### `waitForClose()`

### `destroy()`

## Functions

### `newKernel()`

### `startBridge(kernel: AgentRuntimeKernel)`

### `connect(pipePath: string, token: string)`
