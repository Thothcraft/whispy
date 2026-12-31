# `MemoryExportService.swift`

<small>`MemoryExportService.swift` (swift) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/macos/Desktop/Sources/MemoryExportService.swift)</small>

## actor `MemoryExportService`

### `status(for destination: MemoryExportDestination)`

### `allStatuses()`

### `refreshCloudGrantConnectionStatus(for destination: MemoryExportDestination)`

Refreshes the authoritative connection state for a cloud OAuth connector
(ChatGPT/Claude) after the user authorizes in the browser — only the backend
grant list knows the truth. Network failures intentionally retain the last
known state rather than presenting an authorization as revoked.

### `disconnectCloudOAuthConnection(for destination: MemoryExportDestination)`

Revokes every active OAuth grant for a cloud connector, then clears the
local cached projection. The local state is only cleared after the server
confirms each revoke so a transient failure cannot falsely report a
disconnect.

### `notionConfiguration() -> (token: String, parentPageID: String)`

### `obsidianVaultPath()`

### `storedMCPKey()`

### `ensureMCPKey()`

User-triggered setup only: reuse the owner-bound key or mint one on demand.

### `mcpKeyForLocalConnectorSetup()`

Reuses the cached key or shares an in-flight user-triggered creation.

### `createNewMCPKey()`

Mint a fresh hosted MCP key and make future setup prompts use it.

### `testAgentConnections(hostedKey: String, localToken: String)`

### `markConnected(_ destination: MemoryExportDestination)`

### `exportToNotion(token: String, parentPageID: String)`

### `exportToObsidian(vaultURL: URL)`

### `prepareManualExport(for destination: MemoryExportDestination)`

### `fetchMemories(limit: Int)`

## enum `CodingKeys : String, CodingKey`

## extension `Array`
