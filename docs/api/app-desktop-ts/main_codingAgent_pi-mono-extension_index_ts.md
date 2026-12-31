# `index.ts`

<small>`main/codingAgent/pi-mono-extension/index.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/codingAgent/pi-mono-extension/index.ts)</small>

## interface `DenyRule`

## interface `DenyDecision`

## interface `AuditEntry`

## Functions

### `normalizeBashCommand(command: string)`

### `truncate(s: string, max: number)`

### `auditLogPath()`

Resolve the audit log path. Overridable via OMI_PI_AUDIT_LOG for tests.

### `connectOmiPipe(pipePath: string, token: string)`

### `ensureOmiConnection(pipePath: string, token: string)`

### `omiBridgeTarget()`

### `omiRelayCorrelation()`

### `omiContextFileCorrelation()`

### `execute(_toolCallId, params, signal)`

### `typeBoxSchemaForJsonSchema(schema: Record<string, unknown>)`

### `omiManifestTool(tool: OmiToolManifestEntry)`

### `loadSkillTool()`

### `serviceableProductTools()`

### `registerOmiTools(pi: ExtensionAPI)`
