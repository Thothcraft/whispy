# `byokStore.ts`

<small>`main/agentKernel/byokStore.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/agentKernel/byokStore.ts)</small>

## type `StoredFile = Partial<Record<ByokProvider | 'codex', string>> &`

On-disk shape: provider → base64-encoded safeStorage ciphertext.

## class `ByokKeyStore`

### `constructor(filePath?: string)`

### `getKey(provider: ByokProvider)`

Decrypt and return one provider's key, or null if unset/undecryptable.

### `getCodexKey()`

### `getAllKeys()`

Decrypt and return every stored provider key.

### `setKey(provider: ByokProvider, key: string)`

### `setCodexKey(key: string)`

### `clearKey(provider: ByokProvider)`

Remove one provider's key.

### `clearCodexKey()`

### `clearAll()`

Remove all stored keys (deletes the backing file).

### `setEnrolledFingerprints(fingerprints: ByokEnrolledFingerprints)`

### `getEnrolledFingerprints()`

### `clearEnrolledFingerprints()`

### `validatedProviders()`

### `isActive()`

True when a configured LLM provider has a stored key.
