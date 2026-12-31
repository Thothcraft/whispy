# `whispy.whispy.capture`

<small>`whispy/whispy/capture.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/capture.py)</small>

Capture sessions — orchestrated pre-roll/post-roll window capture.

Used by demos and tests that must coordinate an actuator with a sensor
window (e.g. speak → remote microphone → STT)::

    session = whispy.capture_window(mic, pre_roll=1.0)
    session.start()                       # consumes + pre-roll silence
    speaker.execute(Speak("test seven"))
    window = session.finish(post_roll=1.5)

``finish`` returns a :class:`SensorWindow` covering the whole session —
pre-roll, the action, and post-roll — so the model sees the complete
utterance including its onset.

## class `CaptureSession`

A timed capture over one sensor handle.

``start()`` begins consuming the stream and waits ``pre_roll``
seconds so the retained window includes silence/context before the
orchestrated event. ``finish(post_roll)`` keeps recording for
``post_roll`` seconds after the caller's action completes, then stops
ingestion and returns the full window.

### `__init__(self, handle: SensorHandle, pre_roll: float = 0.0, maxlen: int = 8192)`

### `sensor_id(self) -> str`

`@property`

### `start(self, warmup_timeout: float = 15.0) -> 'CaptureSession'`

Begin consuming the sensor; blocks for the pre-roll period.

Waits until the stream has delivered its first sample before the
pre-roll clock starts — a LAN handle's priming poll can take
seconds on a loaded node, and without this a short session can
finish before any sample arrives.

### `finish(self, post_roll: float = 0.0) -> SensorWindow`

Stop after ``post_roll`` seconds; return the captured window.

### `__enter__(self) -> 'CaptureSession'`

### `__exit__(self, *exc) -> None`

## Functions

### `capture_window(handle: SensorHandle, pre_roll: float = 0.0, maxlen: int = 8192) -> CaptureSession`

Create a capture session over a sensor handle.
