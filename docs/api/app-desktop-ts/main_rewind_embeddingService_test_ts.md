# `embeddingService.test.ts`

<small>`main/rewind/embeddingService.test.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/rewind/embeddingService.test.ts)</small>

## Functions

### `sessionFor(uid: string)`

### `settle()`

Let the backfill's awaits + its 200ms inter-batch pauses run to completion.

### `supply(...batches: RewindFrame[][])`

Queue `frames` for the backfill to find, then nothing (i.e. caught up).
