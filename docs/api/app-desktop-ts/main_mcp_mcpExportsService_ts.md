# `mcpExportsService.ts`

<small>`main/mcp/mcpExportsService.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/mcp/mcpExportsService.ts)</small>

## interface `McpKeyStoreLike`

The store surface the service needs — the real McpKeyStore satisfies it.

## class `McpExportsService`

### `ensureKey(ownerUserId: string, token: string, apiBase: string)`

Reuse this account's stored key, or mint + persist one on first use.

### `hasKey(ownerUserId: string)`

True when this account already has a stored key (no network).

### `storedKey(ownerUserId: string)`

The stored key record for this account (owner-guarded), or null. No network.

### `rotateKey(ownerUserId: string, token: string, apiBase: string)`
