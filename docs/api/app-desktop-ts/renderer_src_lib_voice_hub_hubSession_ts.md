# `hubSession.ts`

<small>`renderer/src/lib/voice/hub/hubSession.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/renderer/src/lib/voice/hub/hubSession.ts)</small>

## type `HubEventIdentity =`

## type `HubSessionEvents =`

## type `HubSession =`

The four per-turn primitives (plus warm/teardown) both providers implement.

## type `HubSocket =`

## type `HubClock =`

Injectable timer so the 180 s idle release is testable with fake timers.

## type `HubSessionOptions =`

## class `BaseHubSession implements HubSession`

### `constructor(opts: HubSessionOptions)`

### `ensureWarm()`

### `isWarm()`

### `teardown()`

### `appendAudio(pcm: Uint8Array)`

### `commitTurn()`

### `cancelTurn()`

### `sendToolResult(callId: string, name: string, output: string)`
