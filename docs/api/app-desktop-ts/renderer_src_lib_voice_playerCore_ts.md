# `playerCore.ts`

<small>`renderer/src/lib/voice/playerCore.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/renderer/src/lib/voice/playerCore.ts)</small>

## type `PullResult =`

## class `PlayerCore`

### `constructor(private readonly cushionSamples: number)`

### `enqueue(samples: Float32Array)`

### `flush()`

### `clear()`

### `pull(out: Float32Array)`

Fill `out` from the queue (zero-padding any shortfall).

## class `PlaybackLevelMeter`

### `observe(frame: Float32Array, wroteAudio: boolean)`
