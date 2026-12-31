# `embedVector.ts`

<small>`main/rewind/embedVector.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/rewind/embedVector.ts)</small>

## type `ScoredHash =`

One scored candidate: a content hash and its similarity to the query.

## type `VectorRow =`

One row of the vector store: a unique content hash and its vector.

## class `TopKSimilar`

### `push(row: VectorRow)`

### `results()`

The retained candidates, strongest first.
