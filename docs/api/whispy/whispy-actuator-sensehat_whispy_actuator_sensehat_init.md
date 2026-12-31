# `whispy-actuator-sensehat.whispy_actuator_sensehat`

<small>`whispy-actuator-sensehat/whispy_actuator_sensehat/__init__.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy-actuator-sensehat/whispy_actuator_sensehat/__init__.py)</small>

Sense HAT LED matrix actuator — 8×8 display for Whispy.

Operations::

    show(pixels, duration_s?)   — set the 8×8 matrix to an RGB pattern
    show_message(text, speed?, color?) — scroll text
    clear()                     — blank the matrix

``pixels`` is 64 cells of ``[r,g,b]`` (0–255) or 0/1 for monochrome.
Success requires the HAT to accept the frame — no fake success when the
hardware is absent.

**`HARDWARE_ID`** = `'rpi-sensehat-matrix'`


## class `_MatrixHandle(ActuatorHandle)` *(internal)*

### `__init__(self, hat, descriptor: ActuatorDescriptor, config: Optional[Dict[str, Any]] = None)`

### `info(self) -> ActuatorDescriptor`

`@property`

### `descriptor(self) -> ActuatorDescriptor`

`@property`

### `execute(self, command: ActuatorCommand) -> ActionResult`

### `close(self) -> None`

## class `SenseHatMatrixAdapter(ActuatorAdapter)`

Discovers the Sense HAT LED matrix (8×8).

### `__init__(self)`

### `metadata(self) -> ActuatorMeta`

### `discover(self) -> List[ActuatorDescriptor]`

### `connect(self, descriptor: ActuatorDescriptor, config: Optional[Dict[str, Any]] = None) -> _MatrixHandle`

### `health(self) -> Dict[str, Any]`

### `close(self) -> None`

**Internal methods**

### `_get_hat(self)`

## Internal functions

### `_sense_hat()`

### `_normalize_pixels(pixels: Any) -> List[List[int]]`

Accept 64 flat cells or 8×8 nested; emit 64 [r,g,b] triples.
