# `PttCaptureHost.ts`

<small>`renderer/src/capture/PttCaptureHost.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/renderer/src/capture/PttCaptureHost.ts)</small>

## type `PttJob =`

## Functions

### `emit(event: CaptureEvent, ownerId: number)`

### `pcmToBuffer(pcm: Int16Array)`

### `stopLevels(job: PttJob)`

### `orbLevelFrom(analyser: AnalyserNode, scratch: Float32Array<ArrayBuffer>)`

### `startLevels(captureId: string, job: PttJob)`

### `startCapture(captureId: string, backfillMs: number, ownerId: number)`

### `drainCapture(captureId: string)`

### `disposeCapture(captureId: string)`
