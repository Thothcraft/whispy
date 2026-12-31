# `embedQueue.ts`

<small>`main/rewind/embedQueue.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/rewind/embedQueue.ts)</small>

## type `PendingEmbed =`

One frame waiting to be embedded.

## class `RecentHashCache`

### `constructor(private readonly capacity: number = RECENT_HASH_CACHE_SIZE)`

### `has(hash: string)`

### `add(hash: string)`

### `clear()`

## class `EmbedQueue`

### `add(frameId: number, text: string, now: number)`

Queue a frame. Blank text is rejected — there is nothing to embed.

### `shouldFlush(now: number)`

True when the batch is full, or the oldest item has waited out the interval.

### `take(limit: number = EMBED_BATCH_SIZE)`

Remove and return up to one batch, oldest first.

## type `EmbedGroup =`

Unique content that must be sent to the embedding API, with every frame that shares it.

## type `EmbedBatchPlan =`
