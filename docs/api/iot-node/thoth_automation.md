# `thoth.automation`

<small>`thoth/automation.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/automation.py)</small>

Automation runtime — portable whispy.Automation specs driven by the SMA loop.

Automations are stored in ``~/.thoth/automations.json`` in the
``whispy-automation/v1`` record format (:class:`whispy.automation.Automation`),
so a spec authored on one node, pushed from Brain, or created in the
dashboard is identical everywhere.

The daemon drives two evaluation paths per tick:

- ``tick(now)`` — time and condition triggers, evaluated against the
  latest prediction context + window features.
- ``on_prediction(prediction, features)`` — event triggers and the
  prediction context for condition/labels gates.

Actions are submitted through ``ActionScheduler`` (debounce/delay/cooldown
still apply — automation ``for_s`` adds a trigger-side hold on top).

## class `AutomationManager`

Persistent automation store + per-tick evaluator.

### `__init__(self, submit: Callable[[Dict[str, Any], Prediction, str], None], path: Optional[Path] = None, on_fire: Optional[Callable[[Automation, Dict[str, Any], Optional[Prediction]], None]] = None)`

### `list(self) -> List[Dict[str, Any]]`

### `get(self, automation_id: str) -> Optional[Automation]`

### `upsert(self, spec: Mapping[str, Any]) -> Automation`

### `remove(self, automation_id: str) -> bool`

### `on_prediction(self, prediction: Prediction, features: Any = None) -> None`

Update the latest-prediction context; fire event triggers.

### `tick(self, now: Optional[float] = None, prediction: Optional[Prediction] = None, features: Any = None) -> None`

Evaluate time and condition triggers for this tick.

**Internal methods**

### `_load(self) -> None`

### `_save(self) -> None`

### `_fire(self, auto: Automation, prediction: Optional[Prediction]) -> None`
