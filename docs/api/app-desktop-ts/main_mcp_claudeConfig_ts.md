# `claudeConfig.ts`

<small>`main/mcp/claudeConfig.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/mcp/claudeConfig.ts)</small>

## type `ClaudeConfig =`

A shape that tolerates any prior config content while we edit one key.

## class `CorruptConfigError extends Error`

### `constructor()`

## interface `ClaudeWriteResult`

## Functions

### `readConfig(path: string)`

Read + parse the config. Missing → {}. Present-but-corrupt → throws (never clobber).

### `entryMatches(existing: unknown, target: McpHttpServerEntry)`

True when the existing entry already equals the target (structural compare).

### `backupDir(path: string)`

### `backupConfig(path: string)`

Copy the config aside before a changing write, pruning to the newest MAX_BACKUPS.

### `pruneBackups(path: string)`
