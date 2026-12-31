# `authStore.ts`

<small>`main/ipc/authStore.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/ipc/authStore.ts)</small>

## class `AuthTokenStore`

### `constructor(filePath?: string)`

### `isAvailable()`

True when OS-backed encryption (DPAPI) is available on this machine.

### `remove(key: string)`

Remove one entry. Deletes the backing file once it holds no entries.

## Functions

### `getStore()`

### `broadcastChanged(key: string)`
