# `whispy-model-occ.whispy_model_occ`

<small>`whispy-model-occ/whispy_model_occ/__init__.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy-model-occ/whispy_model_occ/__init__.py)</small>

ICC RF-MoE occupancy model plugin (``occ-rf-moe``).

Reproduces the ICC multimodal paper's best model — a 5-second-window
Random-Forest mixture-of-experts over Wi-Fi CSI and mmWave radar — as a
native whispy ``Processor``:

* the trained bundle (``models/icc_moe_5s.joblib``) ships with the
  package, so the model works right after ``pip install``;
* preprocessing is native too: the vendored 100 Hz CSI resampler
  (``resampler.py``), the paper's window features (``features.py``), and
  the radar view maps produced by ``whispy_sensor_mmwhat.dsp``
  (``views_b64``/``snr_f`` payload fields);
* deployment-time self-calibration matches the paper's unsupervised
  variants: 2-means clustering of the observed occupancy probabilities
  (threshold = midpoint of centroids) or the median rule
  (``calibrate()``); the last computed threshold is persisted per
  user + CSI/radar sensor pair and reloaded automatically.

Config keys: ``window_s`` (5), ``context_s`` (8 — seconds of context
before the window for fill/interp parity with the paper),
``csi_input``/``radar_input`` (bound input names), ``threshold``
(override), ``calibration_file``.

**`_BUNDLE`** = `Path(__file__).resolve().parent / 'models' / 'icc_moe_5s.joblib'`

**`_CAL_FILE`** = `Path.home() / '.whispy' / 'occ_calibration.json'`

**`SEED`** = `42`


## class `OccMoeModel(Processor)`

5-s CSI+radar RF mixture-of-experts occupancy classifier.

### `__init__(self, config: Optional[Dict[str, Any]] = None)`

### `metadata(self) -> ProcessorMeta`

### `configure(self, config: Dict[str, Any]) -> None`

### `proba(self, window: SensorWindow)`

Featurize the window and return (p, detail) or (None, detail)
when the window is deferred (trailing-second context unseen yet).

### `predict(self, window: SensorWindow) -> Prediction`

### `calibrate(self, probs, method: str = 'kmeans', snrs = None, experts = None, persist: bool = True, csi_sid: Optional[str] = None, radar_sid: Optional[str] = None) -> Dict[str, Any]`

Unsupervised deployment calibration (paper's ``acc_km`` /
``acc_cal``): 2-means clustering of observed occupancy
probabilities -> threshold = midpoint of the two centroids
('mean of means'); ``method='median'`` selects the median
probability instead. Persists per user+sensor pair.

**Internal methods**

### `_load(self)`

### `_resolve_threshold(self, csi_sid: str, radar_sid: str) -> float`

### `_cal_key(self, csi_sid = None, radar_sid = None) -> str`

### `_load_calibration(self, csi_sid, radar_sid)`

### `_save_calibration(self, rec, csi_sid, radar_sid) -> None`

## Internal functions

### `_decode_views(payload: Dict[str, Any])`

payload -> (views (4,24,24) f32, snr float) or None.
