# `turnContext.ts`

<small>`main/agentKernel/turnContext.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/agentKernel/turnContext.ts)</small>

## interface `TurnContextServices`

## interface `AssembleTurnContextInput`

## interface `AssembledTurnContext`

## interface `CompletionDeltaPeek`

## interface `CompletionDeltaItem`

## interface `VoiceSeedSnapshot`

## Functions

### `buildCoordinatorRouteSection(input: AssembleTurnContextInput)`

### `peekCompletionDelta(input: AssembleTurnContextInput)`

### `buildCompletionDeltaItems(sessions: KernelSessionSummary[])`

### `buildContextPacketSection(input: AssembleTurnContextInput)`

### `redactedWorkstreamContextPreview(raw: string, workstreamId: string)`

### `formatTranscriptLine(turn: ConversationTurn)`

### `formatTranscriptDelta(turns: readonly ConversationTurn[])`

### `sanitizeCoordinatorField(text: string, maxLength = 500)`

### `isTerminalRunStatus(status: string)`

### `parseResultText(resultJson: string | null)`
