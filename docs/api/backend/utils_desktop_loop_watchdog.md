# `utils.desktop_loop_watchdog`

<small>`utils/desktop_loop_watchdog.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/desktop_loop_watchdog.py)</small>

Instance-local event-loop progress signal for the desktop backend.

**`_SAFE_NAME`** = `re.compile('[^A-Za-z0-9_.<>-]')`


## class `DesktopLoopWatchdog`

### `__init__(self, *, enabled: bool = True) -> None`

### `request_started(self) -> None`

### `request_finished(self) -> None`

### `is_live(self) -> bool`

### `async heartbeat(self) -> None`

### `start(self) -> None`

### `stop(self) -> None`

### `check(self, *, now: float | None = None) -> None`

**Internal methods**

### `_run(self) -> None`

## class `InFlightRequestsMiddleware`

### `__init__(self, app, *, watchdog: DesktopLoopWatchdog) -> None`

### `async __call__(self, scope, receive, send) -> None`

## Internal functions

### `_stack_path(frame: FrameType | None) -> str`

Only source locations, never source lines, arguments, or locals.
