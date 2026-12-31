# `voicePlaneSupervisor.ts`

<small>`renderer/src/lib/voice/supervisor/voicePlaneSupervisor.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/renderer/src/lib/voice/supervisor/voicePlaneSupervisor.ts)</small>

## type `VoicePlaneSupervisorDeps =`

## class `VoicePlaneSupervisor`

### `constructor(deps: VoicePlaneSupervisorDeps)`

### `notePress()`

A new press supersedes any pending watch — the new turn's release re-arms.

### `noteRelease(lane: VoiceSupervisorLane)`

### `noteCancel()`

### `noteTerminal(kind: string, lane?: VoiceSupervisorLane)`

### `noteProgress(lane?: VoiceSupervisorLane)`

### `dispose()`
