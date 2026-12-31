# `utils.stt.pod_drain`

<small>`utils/stt/pod_drain.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/pod_drain.py)</small>

Process-wide marker: this listen pod has begun draining (SIGTERM).

Set by the SIGTERM handler. Once set, uvicorn closes every client websocket with 1012 and tears down
live sessions; any provider leg that dies from then on died because of our
restart, not because the provider failed. ``LiveLegOutcome`` censors those
deaths so a rolling restart cannot feed the cost-gate burst detector.
The marker is one-way for the life of the process.

## Functions

### `mark_draining() -> None`

### `is_draining() -> bool`

### `install_drain_signal_marker() -> None`

Chain the server's SIGTERM handler; set the marker first, change nothing else.

Called while importing ``main``. uvicorn (0.30, ``Server.capture_signals``)
installs its exit handler with ``signal.signal`` *before* ``config.load()``
imports the app, so ``previous`` is uvicorn's handler and graceful
shutdown is unchanged; the FSR loop-lease handler relies on the same order.
