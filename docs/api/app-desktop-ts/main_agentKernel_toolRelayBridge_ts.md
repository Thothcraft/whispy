# `toolRelayBridge.ts`

<small>`main/agentKernel/toolRelayBridge.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/agentKernel/toolRelayBridge.ts)</small>

## interface `ToolRelayRegistration`

What a registered binding gets handed, to put in its pi subprocess's env.

## interface `BindingAuthority`

## interface `ProductToolContext`

## interface `ToolRelayFallbackEvent`

## interface `ToolRelayBridgeOptions`

## interface `PendingCall`

One in-flight product-tool call awaiting its executor (or a timeout/disconnect).

## class `AgentToolRelayBridge`

### `constructor(options: ToolRelayBridgeOptions)`

### `start()`

Start listening. Idempotent and safe to race — the first call owns the promise.

### `register(sessionId: string, adapterId: string)`

### `closeBinding(sessionId: string, adapterId: string)`

### `close()`

### `pendingCallCount()`

Test/diagnostic seam: total in-flight product-tool calls across all sockets.

## interface `HostToolDispatchContext`

## Functions

### `bindingKey(sessionId: string, adapterId: string)`

### `randomPipePath()`

### `parseFrame(line: string)`

### `plainObject(value: unknown)`

### `write(socket: Socket, payload: Record<string, unknown>)`
