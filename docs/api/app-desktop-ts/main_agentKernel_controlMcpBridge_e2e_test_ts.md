# `controlMcpBridge.e2e.test.ts`

<small>`main/agentKernel/controlMcpBridge.e2e.test.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/agentKernel/controlMcpBridge.e2e.test.ts)</small>

## class `StdioMcpClient`

A tiny MCP client speaking line-delimited JSON-RPC over the child's stdio.

### `constructor(private readonly child: ChildProcessWithoutNullStreams)`

### `request(method: string, params?: Record<string, unknown>)`
