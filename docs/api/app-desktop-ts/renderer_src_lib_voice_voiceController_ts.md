# `voiceController.ts`

<small>`renderer/src/lib/voice/voiceController.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/renderer/src/lib/voice/voiceController.ts)</small>

## type `VoiceEventRecord =`

Timestamped event trail for the live loop-check harness (capped ring).

## Functions

### `record(type: string, detail?: string)`

### `dispatch(event: VoiceSessionEvent)`

### `syncGate()`

### `refreshHeadsetState()`

### `onDeviceChange()`

### `makeCallbacks(mySeq: number)`

### `teardown()`

### `playTtsBlob(blob: Blob)`

### `startFiller()`

### `cancelFiller()`

### `resetTtsPipeline()`

### `playChunkAudio(res: ChunkAudio, gen: number)`
