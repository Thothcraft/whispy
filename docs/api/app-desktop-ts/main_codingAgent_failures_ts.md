# `failures.ts`

<small>`main/codingAgent/failures.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/codingAgent/failures.ts)</small>

## interface `RuntimeFailure`

## class `AdapterRuntimeError extends Error`

### `constructor(failure: RuntimeFailure)`

## Functions

### `extractStructuredDetail(data: unknown)`

Best-effort extraction of a readable string from a JSON-RPC error `data` field.

### `isOpenClawInvalidConfig(diagnostic: string)`

### `providerFromDiagnostic(diagnostic: string)`

### `adapterFailureLabel(adapterId: CodingAgentAdapterId, provider?: string)`

### `compactWhitespace(text: string)`
