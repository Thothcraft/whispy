# `voiceTurnMachine.ts`

<small>`renderer/src/lib/voice/turn/voiceTurnMachine.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/renderer/src/lib/voice/turn/voiceTurnMachine.ts)</small>

## type `Branded <K extends string, T = string> = T &`

## type `VoiceOutputLease =`

## type `VoiceTurnUIProjection =`

The ONLY thing the UI may read.

## type `VoiceTurn =`

## type `VoiceTurnTerminalRecord =`

## type `VoiceTurnModel =`

## type `MutableProjection =`

## type `MutableTurn =`

## type `MutableModel =`

## type `VoiceTurnReduction =`

## Functions

### `phasesEqual(a: VoiceTurnPhase, b: VoiceTurnPhase)`

### `routesEqual(a: VoiceTurnRoute, b: VoiceTurnRoute)`

### `leasesEqual(a: VoiceOutputLease, b: VoiceOutputLease)`

### `fenceID(stored: T | null, incoming: T | null)`

### `cloneTurn(turn: VoiceTurn)`

### `newVoiceTurn(id: VoiceTurnID, intent: VoiceTurnIntent)`

### `stale(model: MutableModel, event: VoiceTurnEvent, effects: VoiceTurnEffect[])`

### `invalid(model: MutableModel, event: VoiceTurnEvent, effects: VoiceTurnEffect[])`
