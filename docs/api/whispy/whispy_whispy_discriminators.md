# `whispy.whispy.discriminators`

<small>`whispy/whispy/discriminators.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/discriminators.py)</small>

Built-in local discriminators over physical descriptors.

A discriminator answers one binary question (occupied?, present?,
moving?, noisy?) from the descriptor dicts produced by
:func:`whispy.descriptors.window_descriptors`. They are deliberately
small — Gaussian class models over a handful of named physical
features — so they run on any node, calibrate in a minute and explain
themselves (per-feature z-distances).

Feature names are ``<sensor_type>.<field>.<stat>`` (e.g.
``radar.snr_db.std``) or ``<sensor_type>.emitters`` for radio scans;
sensors of the same type are averaged.

Calibration (tailored per data type via :data:`RECIPES`):

* **guided** — :class:`CalibrationSession` walks the user through the
  recipe's steps ("leave the room empty", "walk around"…), recording
  labelled descriptor windows, then fits class means/stds.
* **auto** — unlabelled history; a 1-D 2-means split on the recipe's
  primary feature assigns pseudo-labels (the paper's ``acc_km``
  centroid-midpoint idea), then the same fit runs.

An uncalibrated discriminator never guesses: ``predict`` returns
``None``.

**`MIN_STD`** = `0.001`


## class `CalibrationStep`

Decorators: `dataclass(frozen=True)`

- **`label`** = `str`
- **`instruction`** = `str`
- **`seconds`** = `float`

## class `Recipe`

Decorators: `dataclass(frozen=True)`

- **`name`** = `str`
- **`task`** = `str`
- **`data_type`** = `str`
- **`labels`** = `tuple`
- **`features`** = `tuple`
- **`primary`** = `str`
- **`positive_high`** = `bool`
- **`steps`** = `tuple`
- **`auto_min_windows`** = `int`

### `to_dict(self) -> Dict[str, Any]`

## class `Calibration`

Decorators: `dataclass`

- **`method`** = `str`
- **`classes`** = `Dict[str, Dict[str, Dict[str, float]]]`
- **`prior`** = `Dict[str, float]`
- **`created_at`** = `float`
- **`windows`** = `int`

### `to_dict(self) -> Dict[str, Any]`

### `from_dict(cls, d: Mapping[str, Any]) -> 'Calibration'`

`@classmethod`

## class `Discriminator`

Gaussian discriminator over a recipe's physical features.

### `__init__(self, recipe: Recipe, calibration: Optional[Calibration] = None)`

### `name(self) -> str`

`@property`

### `calibrated(self) -> bool`

`@property`

### `calibrate_guided(self, labelled: Mapping[str, Sequence[Mapping[str, float]]]) -> Calibration`

### `calibrate_auto(self, history: Sequence[Mapping[str, float]]) -> Calibration`

### `score(self, features: Mapping[str, float]) -> Optional[Dict[str, Any]]`

### `predict(self, descriptors: Mapping[str, Any], *, device_id: str = '') -> Optional[Prediction]`

### `to_dict(self) -> Dict[str, Any]`

## class `CalibrationSession`

Guided calibration — walk the recipe steps, record windows.

### `__init__(self, discriminator: Discriminator)`

### `current(self) -> Optional[CalibrationStep]`

`@property`

### `record(self, descriptors: Mapping[str, Any]) -> int`

### `next_step(self) -> Optional[CalibrationStep]`

### `finish(self) -> Calibration`

### `status(self) -> Dict[str, Any]`

## class `DiscriminatorBank`

All recipes as discriminators + persisted calibrations.

### `__init__(self, directory: Optional[Path] = None)`

### `save(self, name: str) -> None`

### `reset(self, name: str) -> None`

### `get(self, name: str) -> Discriminator`

### `predict_all(self, descriptors: Mapping[str, Any], *, device_id: str = '', enabled: Optional[Iterable[str]] = None) -> List[Prediction]`

### `to_list(self) -> List[Dict[str, Any]]`

**Internal methods**

### `_path(self, name: str) -> Path`

### `_load(self, name: str) -> Optional[Calibration]`

## Functions

### `features_from_descriptors(descriptors: Mapping[str, Any]) -> Dict[str, float]`

Flatten window descriptors into ``type.field.stat`` features,
averaging sensors of the same type.

### `calibration_dir() -> Path`

## Internal functions

### `_fit(recipe: Recipe, labelled: Mapping[str, Sequence[Mapping[str, float]]], method: str) -> Calibration`

### `_two_means(xs: Sequence[float], iters: int = 50) -> float`

1-D 2-means — returns the centroid midpoint threshold.
