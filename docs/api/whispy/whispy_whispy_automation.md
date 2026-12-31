# `whispy.whispy.automation`

<small>`whispy/whispy/automation.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/automation.py)</small>

Portable automations — triggers + actions as plain dicts (§17, §36).

An automation is a data record that travels between nodes, Brain and
dashboards unchanged::

    {
        "id": "abc123",
        "name": "lights off when empty",
        "enabled": true,
        "trigger": {
            "type": "condition",               # time | condition | event
            "when": "snr_mean > 4",            # rule-language expression
            "labels": ["empty"],               # optional prediction gate
            "for_s": 30.0                      # must hold this long
        },
        "action": {
            "type": "home_assistant",          # executor Action.type
            "config": {"entity_id": "light.hall", "service": "turn_off"},
            "cooldown_seconds": 60.0
        }
    }

Trigger kinds
-------------
- ``time``      — ``interval_s`` periodic, or ``at: ["07:30", "18:45"]``
                  daily wall-clock times (node-local).
- ``condition`` — numeric ``when`` expression over window features
                  (same parser as :class:`RuleProcessor`), optionally
                  gated by ``labels``/``min_confidence`` on the latest
                  prediction. ``for_s`` debounces: the condition must
                  hold continuously before firing.
- ``event``     — ``{"on": "label", "label": "occupied"}`` fires once
                  when the prediction label *becomes* ``label`` (edge).
                  ``{"on": "prediction"}`` fires on every prediction
                  that passes ``labels``/``min_confidence``.

Actions are executor action configs — the same dicts ``Action`` already
accepts — plus ``type: "lan"`` for actuators on other nodes reachable
via ``whispy.lan``::

    {"type": "lan",
     "config": {"host": "10.0.0.22", "port": 5001, "token": "...",
                "actuator": "light-c483",
                "operation": "set_color",
                "params": {"rgb": [0, 255, 0]}}}

String fields in action ``config``/``params`` may reference
``{label}``, ``{confidence}``, ``{device_id}``, ``{model_id}`` and
``{timestamp}`` — rendered at fire time.

## class `Automation`

A stored automation record (trigger + action + runtime state).

Decorators: `dataclass`

- **`id`** = `str`
- **`name`** = `str`
- **`enabled`** = `bool`
- **`trigger`** = `Dict[str, Any]`
- **`action`** = `Dict[str, Any]`
- **`created_at`** = `float`
- **`state`** = `Dict[str, Any]`

### `from_dict(cls, data: Mapping[str, Any]) -> 'Automation'`

`@classmethod`

### `to_dict(self) -> Dict[str, Any]`

## Functions

### `eval_expression(expr: str, ctx: Mapping[str, Any], features: Any = None) -> bool`

Evaluate a rule-language boolean expression against ctx + features.

### `should_fire(auto: Automation, ctx: Mapping[str, Any], now: Optional[float] = None, features: Any = None) -> bool`

Decide whether ``auto``'s trigger fires for this tick/context.

Edge semantics live in ``auto.state`` (mutated in place) — callers
persist it however they like. ``ctx`` carries prediction scalars
(``label``, ``confidence``, ``model_id``); ``features`` is an
optional ``WindowFeatures`` for ``when`` expressions.

### `render(template: Any, fmt: Mapping[str, Any]) -> Any`

Recursively ``{placeholder}``-render strings in a config tree.

### `format_context(prediction: Optional[Prediction], ctx: Optional[Mapping[str, Any]] = None) -> Dict[str, Any]`

Build the ``{...}`` substitution map for an action config.

## Internal functions

### `_feature_resolver(ctx: Mapping[str, Any], features: Any = None)`

Resolve a rule-language identifier from context then features.

``features`` is a ``WindowFeatures``-like object (has ``feature(name)``)
consulted lazily so only identifiers the expression actually uses are
computed. Returns NaN for unknown identifiers — every comparison
against NaN is False, mirroring RuleProcessor's "unknown feature ⇒
no match".

### `_labels_match(trigger: Mapping[str, Any], ctx: Mapping[str, Any]) -> bool`

### `_confidence_ok(trigger: Mapping[str, Any], ctx: Mapping[str, Any]) -> bool`

### `_clock_seconds() -> int`
