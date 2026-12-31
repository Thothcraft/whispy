# `taskEmbeddingService.ts`

<small>`main/tasks/taskEmbeddingService.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/tasks/taskEmbeddingService.ts)</small>

## type `TaskEmbeddingKey =`

## type `TaskSimilarity =`

One scored candidate returned by `searchSimilar`.

## Functions

### `keyOf(source: TaskEmbeddingSource, id: number)`

### `parseKey(key: string)`

Inverse of `keyOf`. Splits on the FIRST ':' — the id is everything after it.

### `readSession()`

### `isExpectedBackendStop(e: unknown)`

### `isProxyAuthExpired(error: unknown)`

### `liveSession()`

### `withFreshEmbedSession(run: (session: EmbedSession) => Promise<T>)`

### `persistEmbedding(source: TaskEmbeddingSource, id: number, vec: Float32Array)`

Persist one vector as a row BLOB on its source table.

### `ensureLoaded()`

Load the index once, lazily, before the first search or backfill.

### `evictLowest()`

Evict the entry with the lowest numeric id (oldest ≈ least useful).
