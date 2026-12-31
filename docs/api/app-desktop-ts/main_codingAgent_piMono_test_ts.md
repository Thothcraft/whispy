# `piMono.test.ts`

<small>`main/codingAgent/piMono.test.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/codingAgent/piMono.test.ts)</small>

## type `FakeProc = EventEmitter &`

## interface `PiInternals`

## type `AttemptContextOverrides = Omit<Partial<AdapterAttemptContext>, 'binding'> &`

## Functions

### `newFakeProc()`

### `internals(adapter: PiMonoAdapter)`

### `seedSessions(adapter: PiMonoAdapter, ...sessionIds: string[])`

### `makeTurnEndEvent(text: string, totalCost = 1.25)`

### `makeErrorTurnEndEvent(errorMessage: string)`

### `newSessionCount(sendCommand: unknown)`
