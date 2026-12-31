# `whispy.whispy.actuators.lan`

<small>`whispy/whispy/actuators/lan.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/actuators/lan.py)</small>

LAN actuator — execute an actuator on another Thoth node (§17, §24).

Config::

    {
        "host": "10.0.0.22", "port": 5001, "token": "<local_token>",
        "actuator": "light-c483",            # id, name, or kind
        "operation": "set_color",
        "params": {"rgb": [0, 255, 0]}
    }

Uses ``whispy.lan()`` — the same authenticated path the client SDK uses.
``succeeded`` requires the remote node to report a real result, never a
transport-level guess.

## class `LanActuator(Actuator)`

Executes ``ActuatorCommand``s on a remote node's local API.

- **`actuator_type`** = `'lan'`

### `execute(self, action: Action, prediction: Prediction) -> ActionResult`
