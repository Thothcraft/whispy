# `hubController.test.ts`

<small>`renderer/src/lib/voice/hub/hubController.test.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/renderer/src/lib/voice/hub/hubController.test.ts)</small>

## class `FakeSession implements HubSession`

### `ensureWarm()`

### `connect()`

Test-only: mark ready, fire onConnected (controller flushes here), resolve.

### `fail(message: string, retryable = true, closeCode?: number)`

### `isWarm()`

### `appendAudio(pcm: Uint8Array)`

### `commitTurn()`

### `cancelTurn()`

### `sendToolResult(callId: string, _name: string, output: string)`

### `teardown()`

## type `Harness =`

## Functions

### `warmed(h: Harness)`

Warm the controller fully: mint → create → connect → resolved.

### `failBeforeConnect(h: Harness, closeCode = 1008)`

### `tripCircuit(h: Harness)`
