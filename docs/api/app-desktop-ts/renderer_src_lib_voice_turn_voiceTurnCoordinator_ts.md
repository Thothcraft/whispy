# `voiceTurnCoordinator.ts`

<small>`renderer/src/lib/voice/turn/voiceTurnCoordinator.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/renderer/src/lib/voice/turn/voiceTurnCoordinator.ts)</small>

## type `VoiceTurnDeadlineCancellation =`

### `schedule(_deadline, afterSeconds, fire)`

## type `VoiceTurnDeadlineScheduling =`

Tests inject a manual clock; production wraps `setTimeout`.

## type `VoiceTurnPresenter =`

The bar/orb store. macOS's `PTTBarPresenter` is the same seam.

## type `VoiceTurnDiagnostics =`

## type `VoiceTurnTimelineEntry =`

## type `VoiceTurnCoordinatorOptions =`

## class `VoiceTurnCoordinator`

### `configure(presenter: VoiceTurnPresenter | null)`

### `setEffectHandler(handler: VoiceTurnEffectHandler | null)`

### `setSnapshotHandler(handler: VoiceTurnSnapshotHandler | null)`

### `begin(intent: VoiceTurnIntent, id: VoiceTurnID = this.mintTurnID())`

The only place a `VoiceTurnID` is manufactured for a real PTT press.

### `send(event: VoiceTurnEvent)`

### `timelineSnapshot()`

### `refreshPresentation()`

### `setUnscopedResponseActive(active: boolean)`

### `reset()`
