# `voiceTurnCoordinator.test.ts`

<small>`renderer/src/lib/voice/turn/voiceTurnCoordinator.test.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/renderer/src/lib/voice/turn/voiceTurnCoordinator.test.ts)</small>

## class `ManualVoiceTurnScheduler implements VoiceTurnDeadlineScheduling`

Port of Swift's `ManualVoiceTurnScheduler` — the fake clock.

### `fire(deadline: string)`

Fires the oldest live timer for this deadline; a no-op if it was cancelled.

### `delayFor(deadline: string)`

## class `RecordingPresenter`

A fake bar store: the presenter port, recording every projection it is given.

### `apply(projection: VoiceTurnUIProjection)`

## class `RealtimeHubWarmWaitResolutionGate`

### `observe(nextRoute: VoiceTurnRoute | null)`
