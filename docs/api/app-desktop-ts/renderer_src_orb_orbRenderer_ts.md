# `orbRenderer.ts`

<small>`renderer/src/orb/orbRenderer.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/renderer/src/orb/orbRenderer.ts)</small>

## type `OrbRect =`

Rounded-rect target for the disc→rect morph, in disc-radius units.

## class `OrbRenderer`

### `render(frame: OrbFrame, rect: OrbRect = DEFAULT_MORPH_RECT)`

Rasterize one frame. `rect` shapes the morph target (expanded surface).

### `readPixels()`

RGBA readback of the current framebuffer (harness invariants).

### `dispose()`
