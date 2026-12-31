# `embeddingClient.ts`

<small>`main/rewind/embeddingClient.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/rewind/embeddingClient.ts)</small>

## type `EmbedSession =`

Where to reach the proxy, and who is asking. Relayed from the renderer.

## type `EmbeddingResponse =`

## type `BatchEmbeddingResponse =`

## Functions

### `requestBody(text: string, taskType: EmbedTaskType)`

Body of one `embedContent` request (also the element shape of a batch).

### `toVector(values: number[] | undefined)`

Validate + normalize one raw `values` array from the API.
