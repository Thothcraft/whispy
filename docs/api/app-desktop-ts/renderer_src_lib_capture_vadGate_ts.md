# `vadGate.ts`

<small>`renderer/src/lib/capture/vadGate.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/renderer/src/lib/capture/vadGate.ts)</small>

## type `VadGateConfig =`

## type `VadTick =`

One tick: either a chunk of the PCM stream to gate, or a VAD verdict update.

## class `VadGate`

### `constructor(private readonly cfg: VadGateConfig)`

### `push(tick: VadTick)`

Feed one tick; returns zero or more chunks to emit downstream, in order.

### `reset()`

Drop all state (session boundary).
