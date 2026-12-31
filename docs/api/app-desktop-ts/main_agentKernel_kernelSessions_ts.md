# `kernelSessions.ts`

<small>`main/agentKernel/kernelSessions.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/agentKernel/kernelSessions.ts)</small>

## class `KernelSessions extends KernelArtifacts`

### `resolveSurfaceSession(input: ResolveSurfaceSessionInput)`

### `clearOwnerState(ownerId: string)`

### `conversationIdForSession(sessionId: string)`

### `conversationIdsForDeletion(ownerId: string, deletionKey: string)`

### `materializeAgentSpawnCard(runId: string)`

### `materializeAgentCompletionCard(runId: string)`

### `sweepOrphanedAgentCompletionCards(limit = AGENT_CARD_SCAN_LIMIT)`

### `listAgentThreadCardsForMainChat(ownerId: string, chatId = 'default')`

### `invalidateBindings(input: InvalidateBindingsInput)`
