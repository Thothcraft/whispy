# `RewindCaptureHost.test.tsx`

<small>`renderer/src/components/rewind/RewindCaptureHost.test.tsx` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/renderer/src/components/rewind/RewindCaptureHost.test.tsx)</small>

## class `FakeTrack extends EventTarget`

### `stop()`

### `die()`

What the OS does when the capture source goes away (NOT our own stop()).

## Functions

### `fakeStream(track: FakeTrack)`

### `settle()`

Let the mount's awaited settings/directive/getUserMedia promises settle.

### `tick(ms: number)`

### `requestCaptureNow()`

### `displayIs1440p()`

Sample a 1440p display, so a tier that downscales is visible in the canvas.

### `setQuality(captureQuality: string)`

### `constraints(call: number)`

The stream constraints of the nth getUserMedia call.
