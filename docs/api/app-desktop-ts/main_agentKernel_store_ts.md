# `store.ts`

<small>`main/agentKernel/store.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/agentKernel/store.ts)</small>

## interface `KernelRunResult`

A single SQLite bind value (positional parameter).
A row read back from SQLite (column name → value).
Result of a mutating statement, as returned by both supported drivers.

## interface `KernelStatement`

Minimal prepared-statement surface satisfied by better-sqlite3 and node:sqlite.

## interface `KernelDatabase`

Minimal database surface satisfied by better-sqlite3's `Database` and node:sqlite's `DatabaseSync`.

## interface `SqliteAgentStoreOptions`

Constructor shape for a {@link KernelDatabase} implementation.
Options for constructing a {@link SqliteAgentStore}.

## interface `SqliteProbeOptions`

Options for {@link probeSqliteRuntime}.

## class `SqliteAgentStore implements AgentStore`

SQLite-backed implementation of {@link AgentStore}. See file header for the driver split.

### `close()`

### `migrate()`

### `withTransaction(work: () => T)`

### `reconcileStartup()`

### `insertSurfaceConversation(input: NewSurfaceConversation)`

### `insertConversationTurn(input: NewConversationTurn)`

### `insertSession(input: NewAgentSession)`

### `insertRun(input: NewAgentRun)`

### `insertAttempt(input: NewRunAttempt)`

### `insertAdapterBinding(input: NewAdapterBinding)`

### `insertArtifact(input: NewAgentArtifact)`

### `appendEvent(input: NewAgentEvent)`

### `insertGrant(input: NewAgentGrant)`

### `insertDesktopContextPacket(input: NewDesktopContextPacket)`

### `insertDesktopDispatch(input: NewDesktopCoordinatorDispatch)`

### `insertDesktopArtifactDelivery(input: NewDesktopArtifactDelivery)`

### `insertDesktopMemoryCandidate(input: NewDesktopMemoryCandidate)`

### `insertDesktopTaskCandidate(input: NewDesktopTaskCandidate)`

### `insertDesktopContextAccessLog(input: NewDesktopContextAccessLog)`

### `upsertDesktopAttentionOverride(input: NewDesktopAttentionOverride)`

### `execute(sql: string, values: unknown[] = [])`

### `getPragma(name: string)`

### `getRow(sql: string, values: unknown[] = [])`

### `getOptionalRow(sql: string, values: unknown[] = [])`

### `allRows(sql: string, values: unknown[] = [])`

## Functions

### `defaultDatabaseFactory()`

### `defaultDatabasePath(stateDir: string | undefined)`

### `applyConnectionPragmas(db: KernelDatabase)`

### `createSchemaMigrationsTable(db: KernelDatabase)`

### `runPhase1Migration(db: KernelDatabase, appliedAtMs: number)`

### `runArtifactLifecycleMigration(db: KernelDatabase, appliedAtMs: number)`

### `tableHasColumn(db: KernelDatabase, tableName: string, columnName: string)`

### `tableDefinitionSql(db: KernelDatabase, tableName: string)`

### `foreignKeysEnabled(db: KernelDatabase)`

### `runDesktopContextPacketsMigration(db: KernelDatabase, appliedAtMs: number)`

### `runDesktopDispatchesMigration(db: KernelDatabase, appliedAtMs: number)`

### `runDesktopArtifactDeliveriesMigration(db: KernelDatabase, appliedAtMs: number)`

### `runDesktopCandidatesMigration(db: KernelDatabase, appliedAtMs: number)`

### `runDesktopContextAccessLogMigration(db: KernelDatabase, appliedAtMs: number)`

### `runDesktopAttentionOverridesMigration(db: KernelDatabase, appliedAtMs: number)`

### `runSurfaceConversationsMigration(db: KernelDatabase, appliedAtMs: number)`

### `runConversationTurnsMigration(db: KernelDatabase, appliedAtMs: number)`

### `runBindingTurnDeliveryMigration(db: KernelDatabase, appliedAtMs: number)`

### `runWorkstreamContinuityMigration(db: KernelDatabase, appliedAtMs: number)`

### `runActiveAttemptAuthorityMigration(db: KernelDatabase, appliedAtMs: number)`

### `runSessionExecutionPolicyMigration(db: KernelDatabase, appliedAtMs: number)`

### `runLegacyIdentityCleanupMigration(db: KernelDatabase, appliedAtMs: number)`

### `runTransaction(db: KernelDatabase, work: () => T)`

### `isInTransaction(db: KernelDatabase)`

### `sessionIdForRun(db: KernelDatabase, runId: string)`

### `placeholders(count: number)`

### `text(value: unknown)`

### `messageFrom(error: unknown)`

### `sessionValues(session: AgentSession)`

### `runValues(run: AgentRun)`

### `attemptValues(attempt: RunAttempt)`

### `bindingValues(binding: AdapterBinding)`

### `eventValues(event: AgentEvent)`

### `artifactValues(artifact: AgentArtifact)`

### `grantValues(grant: AgentGrant)`

### `desktopContextPacketValues(packet: DesktopContextPacket)`

### `desktopDispatchValues(dispatch: DesktopCoordinatorDispatch)`

### `desktopArtifactDeliveryValues(delivery: DesktopArtifactDelivery)`

### `desktopMemoryCandidateValues(candidate: DesktopMemoryCandidate)`

### `desktopTaskCandidateValues(candidate: DesktopTaskCandidate)`

### `desktopContextAccessLogValues(access: DesktopContextAccessLog)`

### `desktopAttentionOverrideValues(override: DesktopAttentionOverride)`

### `desktopAttentionOverrideFromRow(row: Row)`

### `desktopDispatchFromRow(row: Row)`

### `desktopArtifactDeliveryFromRow(row: Row)`

### `nullableText(value: unknown)`

### `nullableNumber(value: unknown)`
