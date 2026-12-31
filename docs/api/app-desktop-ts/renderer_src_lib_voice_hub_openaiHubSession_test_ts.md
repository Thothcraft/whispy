# `openaiHubSession.test.ts`

<small>`renderer/src/lib/voice/hub/openaiHubSession.test.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/renderer/src/lib/voice/hub/openaiHubSession.test.ts)</small>

## class `FakeSocket implements HubSocket`

### `constructor(public spec: Parameters<HubSocketFactory>[0])`

### `send(d: string)`

### `close()`

### `frames()`

### `types()`

## Functions

### `makePlayer()`

### `makeEvents()`

### `connect(h: ReturnType<typeof harness>)`

Drive ensureWarm through socket-open + provider ready, then clear setup frames.
