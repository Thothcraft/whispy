# `whispy.whispy.textual`

<small>`whispy/whispy/textual.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/textual.py)</small>

Textual descriptors — short, human-readable cues per sensor.

Physical descriptors (:mod:`whispy.descriptors`) are numbers. Textual
descriptors turn them — and, where a small on-device model helps, the
raw data itself — into one sentence per sensor plus structured
``cues``. The LLM context builder reads these instead of raw frames:

=============  ==========================================  ==============
data type      textual cue                                 model
=============  ==========================================  ==============
microphone     ``speech: "turn the lights off"``           whisper-stt (tiny.en)
camera         ``2 people visible``                         opencv-haar-person
camera         ``face: Gad (distance 6.8)``                 opencv-haar-face → pca-face-recognizer
radar / csi    ``high motion (SNR std 2.9 dB)``             rules over descriptors
imu            ``moving (|a| std 1.4)``                     rules over descriptors
ble/wifi scan  ``11 emitters; strongest watch -45 dBm``     rules over descriptors
=============  ==========================================  ==============

Model providers are optional: if the plugin isn't installed or fails,
the sensor still gets its rule-based sentence and the cue carries an
``error``. Model providers are rate-limited (``min_interval_s``) and
cache their last result so a 2 Hz loop never runs Whisper twice a
second.

    from whispy.textual import TextualDescriber
    describer = TextualDescriber.default()           # rules + installed models
    text = describer.describe(window)                # {sensor_id: {"text", "cues"}}

**`TEXT_MAX`** = `240`


## class `ModelTextProvider`

Runs a small model on one sensor type and renders its prediction.

Decorators: `dataclass`

- **`name`** = `str`
- **`sensor_types`** = `tuple`
- **`models`** = `tuple`
- **`render`** = `Callable[[List[Any]], Optional[Dict[str, Any]]]`
- **`config`** = `Dict[str, Dict[str, Any]]`
- **`min_interval_s`** = `float`
- **`factory`** = `Optional[ModelFactory]`
- **`_handles`** = `Optional[List[Any]]`
- **`_error`** = `str`
- **`_last`** = `Dict[str, float]`
- **`_cache`** = `Dict[str, Dict[str, Any]]`

### `describe(self, window: SensorWindow, sensor_id: str, now: float) -> Optional[Dict[str, Any]]`

**Internal methods**

### `_load(self) -> bool`

## class `TextualDescriber`

Rule sentences for every sensor + optional model providers.

### `__init__(self, providers: Iterable[ModelTextProvider] = ())`

### `default(cls, *, speech: bool = True, person: bool = True, face: bool = True, face_recognizer: Optional[Dict[str, Any]] = None, factory: Optional[ModelFactory] = None) -> 'TextualDescriber'`

`@classmethod`

### `describe(self, window: SensorWindow, physical: Optional[Mapping[str, Any]] = None, now: Optional[float] = None) -> Dict[str, Dict[str, Any]]`

### `summary(self, described: Mapping[str, Mapping[str, Any]]) -> str`

All sensor sentences joined — a compact scene line.

## Functions

### `physical_sentence(desc: Mapping[str, Any]) -> Dict[str, Any]`

One sentence + cues for a physical descriptor of any type.

### `speech_provider(variant: str = 'tiny.en', **kw: Any) -> ModelTextProvider`

### `person_provider(**kw: Any) -> ModelTextProvider`

### `face_provider(recognizer_config: Optional[Dict[str, Any]] = None, **kw: Any) -> ModelTextProvider`

## Internal functions

### `_field(desc: Mapping[str, Any], name: str, stat: str) -> Optional[float]`

### `_level(x: float, low: float, high: float) -> str`

### `_default_factory(name: str, config: Dict[str, Any]) -> Any`

### `_sub_window(window: SensorWindow, sensor_id: str) -> SensorWindow`

### `_render_speech(preds: List[Any]) -> Optional[Dict[str, Any]]`

### `_render_person(preds: List[Any]) -> Optional[Dict[str, Any]]`

### `_render_face(preds: List[Any]) -> Optional[Dict[str, Any]]`
