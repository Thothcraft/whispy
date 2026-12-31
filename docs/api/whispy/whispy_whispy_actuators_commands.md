# `whispy.whispy.actuators.commands`

<small>`whispy/whispy/actuators/commands.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/actuators/commands.py)</small>

Typed actuator commands — ergonomic constructors over ActuatorCommand.

speaker.execute(Speak("hello"))
speaker.execute(SetVolume(0.7))
matrix.execute(ShowPattern([[1,0,1],[0,1,0],[1,0,1]]))

## class `Speak(ActuatorCommand)`

Speak ``text`` through a speaker actuator (TTS).

### `__init__(self, text: str, *, rate: Optional[int] = None, volume: Optional[float] = None, **kw: Any)`

## class `Play(ActuatorCommand)`

Play raw/encoded audio through a speaker actuator.

### `__init__(self, audio: Any, *, encoding: str = 'pcm_s16le', sample_rate: int = 16000, **kw: Any)`

## class `Stop(ActuatorCommand)`

Stop any in-flight output on the actuator.

### `__init__(self, **kw: Any)`

## class `SetVolume(ActuatorCommand)`

Set output volume (0.0–1.0).

### `__init__(self, level: float, **kw: Any)`

## class `ShowPattern(ActuatorCommand)`

Display a pixel pattern on a matrix actuator.

``pixels`` is an 8×8 (or device-sized) array of ``(r,g,b)`` tuples or
0/1 cells for monochrome matrices.

### `__init__(self, pixels: List[Any], *, duration_s: float = 0.0, **kw: Any)`

## class `ShowMessage(ActuatorCommand)`

Scroll a text message on a matrix actuator.

### `__init__(self, text: str, *, speed: float = 0.1, color: Optional[List[int]] = None, **kw: Any)`

## class `Clear(ActuatorCommand)`

Clear/blank a matrix or display actuator.

### `__init__(self, **kw: Any)`
