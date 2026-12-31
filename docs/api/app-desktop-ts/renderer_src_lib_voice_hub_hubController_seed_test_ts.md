# `hubController.seed.test.ts`

<small>`renderer/src/lib/voice/hub/hubController.seed.test.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/renderer/src/lib/voice/hub/hubController.seed.test.ts)</small>

## class `FakeSession implements HubSession`

### `ensureWarm()`

### `connect()`

### `isWarm()`

### `beginTurn()`

### `appendAudio()`

### `commitTurn()`

### `cancelTurn()`

### `sendToolResult()`

### `teardown()`

## type `SeedSnapshot =`

## Functions

### `harness(fetchSeed?: () => Promise<SeedSnapshot>)`

### `warm(h: ReturnType<typeof harness>)`

Warm fully: mint → create → connect.
