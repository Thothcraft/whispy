# `thoth.daemon.actions`

<small>`thoth/daemon/actions.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/daemon/actions.py)</small>

Action scheduling — delay, debounce, cooldown, cancellation (§17, §55).

The SMA loop calls :meth:`ActionScheduler.submit` once per (model, action)
per tick with the latest prediction. Submission is non-blocking: timing
policy is evaluated here and due actions are executed on a bounded worker
pool so a slow actuator never stalls inference or capture recording.

Semantics (Architecture v3.0 §17, §36):

- **debounce_seconds** — the qualifying condition must hold continuously
  for this long before the action may fire. A flicker resets the clock.
- **delay_seconds** — after the condition holds, wait this long before
  firing (e.g. "turn the light off 180 s after the room is empty").
- **cancellation** — if the condition clears while a fire is pending
  (occupancy returns), the pending fire is cancelled.
- **cooldown_seconds** — minimum interval between actual fires of the
  same action. Cooldown is only consumed by a real dispatch, never by a
  gated/rejected prediction.
- **stable identity** — each action is keyed by model + actuator type +
  target config, so two distinct actions of the same type never share a
  timer.

## class `_ActionState` *(internal)*

### `__init__(self, key: str, action: Any, action_cfg: Dict[str, Any])`

## class `ActionScheduler`

Non-blocking action dispatcher with timing policy and workers.

### `__init__(self, workers: int = 4, queue_size: int = 64, clock: Callable[[], float] = time.monotonic, autostart: bool = True, executor: Optional[Callable[[Any, Any], Any]] = None)`

### `submit(self, action_cfg: Dict[str, Any], prediction: Any, model_id: str = '') -> None`

### `dispatch(self, action_cfg: Dict[str, Any], prediction: Any, model_id: str = '') -> None`

### `fire_now(self, action_cfg: Dict[str, Any], prediction: Any, model_id: str = '') -> None`

Dispatch immediately — the caller (automations) already decided
the action should fire. Cooldown is still honored via last_fired.

### `fire_due(self, now: Optional[float] = None) -> int`

Synchronously fire all due actions (test/manual driver).

### `stop(self) -> None`

### `pending(self) -> Dict[str, float]`

Snapshot of armed actions and their due times (diagnostics).

**Internal methods**

### `_run(self) -> None`

### `_fire(self, key: str, now: float) -> None`

### `_worker(self) -> None`

### `_default_executor(self, key: str, action: Any, pred: Any) -> None`

### `_record(self, key: str, action: Any, pred: Any, result: Optional[Any] = None, status: Optional[str] = None, detail: str = '') -> None`

## Internal functions

### `_qualifies(action: Any, prediction: Any) -> bool`

Whether a prediction passes an action's confidence/label gates.

### `_action_key(model_id: str, action: Any, action_cfg: Dict[str, Any]) -> str`

Stable identity for an action: model + type + name + target config.

Two unnamed actions of the same type but different targets get
different keys because their ``config`` differs.
