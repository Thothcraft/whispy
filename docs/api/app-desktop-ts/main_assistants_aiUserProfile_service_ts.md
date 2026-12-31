# `service.ts`

<small>`main/assistants/aiUserProfile/service.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/assistants/aiUserProfile/service.ts)</small>

## type `CacheEntry =`

## class `ProfileHttpError extends Error`

Error raised by a non-OK response. Carries only the status, never a body.

### `constructor(readonly status: number)`

## class `StaleSessionError extends Error`

The session changed before a fenced request was dispatched.

### `constructor()`

## class `NotSignedInError extends Error`

### `constructor()`

## Functions

### `codeForError(e: unknown)`

### `describeError(e: unknown)`

### `toMs(v: unknown)`

### `currentUid()`

### `storeIfCurrent(uid: string | null, profile: AiUserProfile | null)`

Store a result only if the account that asked is still the one signed in.

### `commitMutation(uid: string | null, profile: AiUserProfile | null)`

### `cachedForCurrentUser()`

### `run(label: string, fn: () => Promise<T>)`

### `isFresh(now: number = Date.now())`

### `dropLegacy()`
