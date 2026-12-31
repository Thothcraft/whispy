# `utils.stt.live_outcome`

<small>`utils/stt/live_outcome.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/stt/live_outcome.py)</small>

Exactly-once settlement of a serving decision and its health evidence.

Socket liveness is deliberately not an input. The owner either hands this
outcome to a PendingLiveFailover, rejects a connection, or ends normally.
There is no health writer in a death getter, send, or transport close.

## class `LiveLegOutcome`

### `__init__(self, target: str, language: str, uid: str | None, generations: dict[str, int] | None, record: Callable[..., Any], *, client_has_left: Callable[[], bool] | None = None, text_seen: Callable[[], bool] | None = None) -> None`

### `observe_death(self) -> None`

Freeze whether this provider death was observed while serving was eligible.

### `claim(self, reason: str, *, connect: bool = False) -> str`

Transfer settlement to the serving decision before closing transport.

### `settle(self, *, text_seen: bool = False, emit_fallback: Callable[[], None] | None = None) -> bool`

### `close(self, text_seen: bool) -> None`

**Internal methods**

### `_pod_draining() -> bool`

`@staticmethod`

### `_ineligible(self) -> bool`

## Functions

### `record_managed_leg_handoff(socket: Any) -> None`

Called by the connector, independently of the terminal settlement path.
