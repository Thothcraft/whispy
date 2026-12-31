# `mcpKeyStore.ts`

<small>`main/mcp/mcpKeyStore.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/mcp/mcpKeyStore.ts)</small>

## interface `McpKeyRecord`

A decrypted hosted MCP key plus the metadata needed to rotate/revoke it.

## interface `StoredFile`

On-disk shape: owner uid + metadata + base64 safeStorage ciphertext of the key.

## class `McpKeyStore`

### `constructor(filePath?: string)`

### `read(ownerUserId: string)`

### `write(ownerUserId: string, record: McpKeyRecord)`

Encrypt and persist the hosted key for `ownerUserId`, replacing any prior record.

### `storedId()`

The backend key id of the stored record (any owner), for revoke-on-rotate.

### `has(ownerUserId: string)`

True when a key record is present for this exact owner.

### `clearAll()`

Remove the stored key (deletes the backing file). Called on sign-out.
