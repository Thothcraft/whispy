# `acp.ts`

<small>`main/codingAgent/acp.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/codingAgent/acp.ts)</small>

## type `ResponseHandler =`

## type `PendingToolActivity =`

## class `AcpError extends Error`

### `constructor(message: string, code: number, data?: unknown)`

## interface `AcpRuntimeAdapterOptions`

## class `AcpRuntimeAdapter implements RuntimeAdapter`

### `start()`

### `stop()`

### `restart()`

### `setNotificationHandler(handler: AcpNotificationHandler | null)`

### `openBinding(input: OpenBindingInput)`

### `resumeBinding(input: ResumeBindingInput)`

### `cancelAttempt(context: CancelAttemptContext)`

### `closeBinding()`

## Functions

### `sanitizeProxyUrl(value: string)`

### `appendRecentStderr(current: string, next: string)`

### `parsePositiveInt(value: string | undefined)`
