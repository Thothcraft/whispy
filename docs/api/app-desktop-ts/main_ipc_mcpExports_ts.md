# `mcpExports.ts`

<small>`main/ipc/mcpExports.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/ipc/mcpExports.ts)</small>

## Functions

### `isCliConnector(id: McpConnectorId)`

### `getService()`

### `apiBase()`

### `broadcastChanged()`

Ping every renderer so the Connections UI re-reads connector status.

### `storedKey(ownerUserId: string)`

### `claudeStatus(base: string, key: string | undefined)`

### `cliStatus(id: CliConnectorId, base: string, key: string | undefined)`

### `snapshot(ownerUserId: string)`

### `rotate(token: string, ownerUserId: string)`

Rotate the hosted key and rewrite any already-connected config connectors.

### `cloudInfo()`

### `openMemoryPack(provider: MemoryPackProvider, memories: ExportMemory[])`

### `openCloudConnector(url: string)`

Open a cloud connector's provider connector page (the assisted "open & guide").
