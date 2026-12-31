# `whispy.whispy.conformance`

<small>`whispy/whispy/conformance.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/conformance.py)</small>

Plugin conformance checks — the acceptance gate for new packages.

Symmetrical to :func:`whispy.sensors.check_driver`:

- :func:`check_sensor_adapter` — discover → connect → stream → close
- :func:`check_model_plugin` — metadata → predict on a fixture window
- :func:`check_actuator_adapter` — discover → connect → execute → close

Every hardware/model package should pass its check before being
accepted. Checks never fake success: a plugin that cannot produce real
samples or a confirmed action result fails explicitly.

## Functions

### `check_sensor_adapter(adapter, max_samples: int = 3, timeout_s: float = 10.0, config: Optional[Dict[str, Any]] = None) -> Dict[str, Any]`

Conformance: discover → connect → stream → health → close.

Adapters with no attached hardware pass ``discover`` but skip the
stream check — ``report["skipped"]`` lists why.

### `check_model_plugin(model_cls, config: Optional[Dict[str, Any]] = None, window: Optional[SensorWindow] = None) -> Dict[str, Any]`

Conformance: instantiate → metadata → predict(fixture window).

The default window carries one synthetic ``fixture`` sensor; models
that require specific modalities may abstain/unknown — the check only
requires a valid :class:`Prediction`, not a particular label.

### `check_actuator_adapter(adapter, probe: bool = False, config: Optional[Dict[str, Any]] = None) -> Dict[str, Any]`

Conformance: discover → connect → (optional) execute → close.

``probe=False`` (default) never fires a physical effect — it verifies
the handle exists and reports its operations. ``probe=True`` executes
a ``noop``/``status`` command when the descriptor advertises one, so
CI stays safe on real hardware.

## Internal functions

### `_report(name: str) -> Dict[str, Any]`

### `_check(report: Dict[str, Any], name: str, ok: bool, detail: str = '') -> bool`
