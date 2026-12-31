# `controlMcpBridge.ts`

<small>`main/agentKernel/controlMcpBridge.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/agentKernel/controlMcpBridge.ts)</small>

## interface `ControlMcpRegistration`

What a registered binding gets handed, to put in its MCP server's env.

## interface `BindingAuthority`

## interface `ControlMcpBridgeOptions`

## class `AgentControlMcpBridge`

### `constructor(options: ControlMcpBridgeOptions)`

### `start()`

### `register(sessionId: string, adapterId: string)`

### `close()`

## type `McpAdvertisedTool = AgentControlToolDefinition |`

## Functions

### `bindingKey(sessionId: string, adapterId: string)`

### `randomPipePath()`

### `parseFrame(line: string)`

### `plainObject(value: unknown)`

### `write(socket: Socket, payload: Record<string, unknown>)`
