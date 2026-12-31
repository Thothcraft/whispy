# `pcmWorkletCore.ts`

<small>`renderer/src/lib/capture/pcmWorkletCore.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/renderer/src/lib/capture/pcmWorkletCore.ts)</small>

## type `PcmWorkletOptions =`

## class `StreamingResampler`

### `constructor(fromRate: number, toRate: number)`

### `process(input: Float32Array)`

## class `PcmFramer`

### `constructor(opts: PcmWorkletOptions)`

### `push(quantum: Float32Array)`

Push one render quantum; return every complete Int16 frame it completed.
