# `whispy.whispy.actuators.device`

<small>`whispy/whispy/actuators/device.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/actuators/device.py)</small>

Device actuator — local hardware effects (GPIO, buzzer, scripts).

Success requires a confirmed effect: a GPIO backend that actually wrote
the pin, a handler callback that returned without raising, or a shell
command that exited 0. Missing hardware → ``unsupported``/``failed``,
never silent success (§46: "no success is returned for nonexistent
hardware").

## class `DeviceActuator(Actuator)`

Executes local device actions.

Config::

    {"action": "gpio_toggle", "pin": 18, "state": "HIGH",
     "duration_sec": 5.0}
    {"action": "shell", "command": "/opt/thoth/estop.sh"}
    {"action": "buzzer", "frequency": 2000, "duration_sec": 0.5}

GPIO uses ``gpiozero`` when installed; otherwise the action reports
``unsupported`` rather than pretending to toggle a pin.

- **`actuator_type`** = `'device'`

### `execute(self, action: Action, prediction: Prediction) -> ActionResult`

**Internal methods**

### `_gpio(self, cfg: Dict[str, Any]) -> ActionResult`

### `_shell(self, cfg: Dict[str, Any], timeout: float) -> ActionResult`

## Functions

### `register_handler(kind: str, handler: Callable[[Action, Prediction], Any]) -> None`

Register a hardware callback for a device action kind.

The handler performs the physical effect and returns a truthy/None
value on success or raises on failure.
