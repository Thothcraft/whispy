# `mcpMintClient.ts`

<small>`main/mcp/mcpMintClient.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/mcp/mcpMintClient.ts)</small>

## interface `MintedMcpKey`

A freshly minted key — the only time the raw `key` is available.

## interface `McpKeyInfo`

Key metadata as listed by the backend (never includes the secret).

## Functions

### `base(apiBase: string)`

Injectable fetch so tests can mock the network. Defaults to global fetch.

### `authHeaders(token: string)`

### `asError(res: Response, verb: string)`
