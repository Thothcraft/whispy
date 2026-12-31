# `orbAnimator.ts`

<small>`renderer/src/orb/orbAnimator.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/renderer/src/orb/orbAnimator.ts)</small>

## class `OrbAnimator`

### `constructor(canvas: HTMLCanvasElement, params: OrbParams = DEFAULT_ORB_PARAMS)`

### `setState(state: OrbState)`

### `setSpeechActive(active: boolean)`

### `setAmplitude(a: number, lane: AmplitudeLane = 'mic')`

### `summon()`

Play the genesis spring (materialize from scale 0).

### `failGesture()`

### `setMorphTarget(target: 0 | 1, rect: OrbRect = DEFAULT_MORPH_RECT)`

Drive the disc↔rounded-rect morph (0 = disc, 1 = expanded rect).

### `setVisible(visible: boolean)`

0fps when hidden — stops the loop entirely.

### `dispose()`
