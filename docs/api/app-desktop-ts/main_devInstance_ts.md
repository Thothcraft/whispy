# `devInstance.ts`

<small>`main/devInstance.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/devInstance.ts)</small>

## interface `DevInstance`

Canonical primary-checkout ports — unchanged from the historical defaults.

## Functions

### `hashToRange(key: string, base: number, span: number)`

### `intEnv(value: string | undefined, fallback: number)`

### `cdpFromEnv(env: NodeJS.ProcessEnv, fallback: number)`

### `linkedNameUnderWorktrees(primaryRoot: string, startDir: string)`

If `startDir` lives under `<primaryRoot>/.worktrees/<name>/…`, return `<name>`; else null.
