# `pcmRing.ts`

<small>`renderer/src/lib/capture/pcmRing.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/renderer/src/lib/capture/pcmRing.ts)</small>

## class `PcmRing`

### `constructor(private readonly capacity: number)`

@param capacity retained-sample floor (e.g. PRE_ROLL_MS/1000 * 16000).

### `push(chunk: Int16Array)`

### `drain(sampleCount = this.samples)`

### `clear()`
