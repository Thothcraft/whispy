# `hubController.ts`

<small>`renderer/src/lib/voice/hub/hubController.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/renderer/src/lib/voice/hub/hubController.ts)</small>

## type `HubCascadeHandoff =`

## type `HubControllerError =`

## type `HubControllerEvents =`

## type `HubSessionSpec =`

## type `HubControllerOptions =`

## class `HubWarmAbortedError extends Error`

### `constructor()`

## class `HubCircuitOpenError extends Error`

### `constructor()`

## class `HubController`

### `ensureWarm()`

### `isWarm()`

### `isAvailable()`

### `requiredInputSampleRate()`

### `teardownSession()`

### `requestSessionRefresh(reason: string)`

### `appendAudio(turnID: VoiceTurnID, pcm: Uint8Array)`

### `commitTurn(turnID: VoiceTurnID)`

### `cancelTurn(turnID: VoiceTurnID)`

### `sendToolResult(callId: string, name: string, output: string)`

### `handoffWarmWaitToCascade(turnID: VoiceTurnID)`

### `voiceTurnDidTerminate(turnID: VoiceTurnID)`

### `markSeedKeyProduced(key: string)`

### `refreshSeedContext()`
