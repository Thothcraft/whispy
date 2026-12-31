# `voiceOutputCoordinator.ts`

<small>`renderer/src/lib/voice/turn/voiceOutputCoordinator.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/renderer/src/lib/voice/turn/voiceOutputCoordinator.ts)</small>

## type `VoiceOutputSnapshot =`

## type `VoiceOutputCoordinatorOptions =`

## class `VoiceOutputCoordinator`

### `beginTurn(id: VoiceTurnID = this.mintTurnID())`

Swift `beginTurn(id: VoiceTurnID = VoiceTurnID())` (:41).

### `endTurn(requestedTurnID: VoiceTurnID)`

Swift `endTurn` (:49) — no-op unless the requested turn is current.

### `interrupt(requestedTurnID: VoiceTurnID)`

Swift `interrupt` (:58) — revokes the lease but KEEPS the turn open.

### `acquire(lane: VoiceOutputLane, requestedTurnID: VoiceTurnID)`

### `release(lease: VoiceOutputLease)`

Swift `release` (:83) — exact lease identity AND the turn must still own it.

### `snapshot()`

## Functions

### `accepts(started: boolean)`
