# `window.ts`

<small>`main/bar/window.ts` (ts) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/desktop/windows/src/main/bar/window.ts)</small>

## Functions

### `setBarRenderActive(active: boolean)`

### `displayLike(d: Electron.Display)`

### `send(channel: string, ...args: unknown[])`

### `broadcast(channel: string, ...args: unknown[])`

### `broadcastVisibility()`

Overlay-compat visibility broadcast (onboarding voice step relies on it).

### `applyBarContentProtection(win: BrowserWindow)`

### `ensureBarWindow()`

### `applyClickThrough(win: BrowserWindow)`

### `primeBarWindow(win: BrowserWindow)`

### `parkWindow(win: BrowserWindow)`

### `unparkWindow(win: BrowserWindow, bounds: Rect)`

### `cancelPendingReveal()`

Invalidate an armed-but-not-yet-shown reveal (its token + fallback timer).

### `presentBar(win: BrowserWindow, mode: BarMode, reveal: BarReveal, bounds: Rect)`

### `commitReveal(token: number)`

### `diag(msg: string)`

### `peekTick()`

### `clickTick()`

### `startPeekWatch()`

### `stopPeekWatch()`

### `hideBarNow()`

### `pttTrace(msg: string)`

### `sendPtt(phase: 'down' | 'up')`

### `onGestureStart()`

### `onGestureEnd(kind: GestureKind)`
