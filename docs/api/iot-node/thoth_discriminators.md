# `thoth.discriminators`

<small>`thoth/discriminators.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/discriminators.py)</small>

Node runtime for whispy's built-in discriminators.

Each tick the daemon hands the current window's descriptors here:

* an active guided :class:`~whispy.discriminators.CalibrationSession`
  records them for the current step;
* a bounded feature history feeds automated (2-means) calibration;
* every calibrated + enabled discriminator predicts, at most once per
  ``interval_s``. Predictions flow through the same path as model
  predictions (edge events, automations, notifications).

Config (``config["discriminators"]``)::

    {"interval_s": 2.0, "disabled": ["noise-mic"]}

**`HISTORY_MAX`** = `4000`


## class `DiscriminatorRuntime`

### `__init__(self, get_config: Callable[[], Mapping[str, Any]], directory: Optional[Path] = None, clock: Callable[[], float] = time.time)`

### `enabled_names(self) -> List[str]`

### `observe(self, descriptors: Mapping[str, Any], *, device_id: str = '', now: Optional[float] = None) -> List[Any]`

### `start_guided(self, name: str) -> Dict[str, Any]`

### `next_step(self) -> Dict[str, Any]`

### `finish(self) -> Dict[str, Any]`

### `cancel(self) -> Dict[str, Any]`

### `calibrate_auto(self, name: str) -> Dict[str, Any]`

### `reset(self, name: str) -> Dict[str, Any]`

### `status(self) -> Dict[str, Any]`

**Internal methods**

### `_cfg(self) -> Dict[str, Any]`
