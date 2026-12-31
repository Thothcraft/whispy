# `cliConnectors.ts`

<small>`main/mcp/cliConnectors.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/mcp/cliConnectors.ts)</small>

## interface `CliConnectorProbe`

## Functions

### `sanitize(message: string)`

Remove `Authorization: Bearer <token>` from a surfaced error message.

### `run(cmd: string, args: string[], env?: NodeJS.ProcessEnv)`

Run a CLI with an arg array (no shell), a 20s cap, and token-scrubbed errors.

### `tomlScalar(raw: string)`

### `yamlScalar(raw: string)`

### `codexOwnedEntry(lines: string[])`

### `hermesOwnedEntry(lines: string[])`

### `openclawServerJson(url: string, key: string)`

### `codexBlock(url: string, key: string)`

### `codexOwnedSection(lines: string[])`

### `hermesBlock(url: string, key: string)`

### `hermesServersSection(lines: string[])`

### `hermesOwnedRange(lines: string[])`

### `hermesOwnedBlock(text: string)`

Slice out the owned `mcp_servers` → `omi-memory` block (null when absent).
