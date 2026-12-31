# `voiceHubTurnDriver.ts`

<small>`renderer/src/lib/voice/turn/voiceHubTurnDriver.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/renderer/src/lib/voice/turn/voiceHubTurnDriver.ts)</small>

## type `VoiceHubTurnDriverDeps =`

## class `VoiceHubTurnDriver`

### `constructor(deps: VoiceHubTurnDriverDeps)`

### `warm()`

### `requestSessionRefresh(reason: string)`

### `teardown()`

### `dispose()`

### `end()`

The delegated hold was released — finalize + resolve the turn.

### `cancel()`

The delegated hold was aborted (Esc / focus loss).

### `refreshSeedContext()`
