# `captureDirective.ts`

<small>`main/rewind/captureDirective.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/rewind/captureDirective.ts)</small>

## type `CaptureDirectiveState =`

macOS `batteryCaptureIntervalMultiplier = 3.0`: capture 3× slower on battery.
macOS wake settle: after `didWake`, wait 1.5s before restarting capture.
macOS debounces screen lock/unlock within ~1s to ignore momentary flicker.

## Functions

### `pushDirective()`
