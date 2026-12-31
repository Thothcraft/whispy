# `thoth.task_models`

<small>`thoth/task_models.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/task_models.py)</small>

Two models per sensing task, switchable at runtime (thothcraft-omi D-10).

Tasks and their registered models::

    presence  presence-snr@1 (light)      per-direction radar SNR threshold
              presence-occ-hier@2 (heavy) radar-repo occ-rf-hier late fusion
    zone      zone-snr@1 (light)          strongest SNR sector + range threshold
              zone-clf@1 (heavy)          classifier trained on room calibration
    activity  har-rules@1 (light)         IMU variance/frequency/inclination rules
              har-gbm@1 (heavy)           gradient boosting on activity calibration

The selection lives in ``models_active.json``; calibration artefacts
(empty-room background, per-sector thresholds, ``r_th``, trained
classifiers) in ``task_models/``. All processing stays on the node.

Inputs:

* radar — ``radar_frame`` samples carrying ``views_b64`` (rd/ra/re/xy
  24×24 log1p, ``whispy_sensor_mmwhat.dsp``); the RA view's rows are range
  bins, columns azimuth −60…+60°.
* CSI — ``csi_raw`` samples (``iq`` int8 pairs) from the left/right ESP32
  links; side is taken from config ``sensing.csi_sides`` or the sample's
  ``side`` field, otherwise sorted sensor ids → L, R.
* IMU — ``imu.window.v1`` observations (``axes`` x/y/z in g, ``rate_hz``).

**`ZONES`** = `('L_NEAR', 'M_NEAR', 'R_NEAR', 'L_FAR', 'M_FAR', 'R_FAR')`

**`SECTORS`** = `('L', 'M', 'R')`

**`_ANGLES`** = `np.linspace(-60.0, 60.0, 24)`

**`_EPS`** = `1e-06`

**`RADAR_VIEW_NAMES`** = `('rd', 'ra', 're', 'xy')`

**`_IMU_KEYS`** = `('mag_mean', 'mag_std', 'energy', 'band_ratio', 'dom_freq', 'incl_deg', 'gx', 'gy', 'gz')`


## class `SectorSNR`

Per-direction SNR of the RA view against an empty-room background.

### `__init__(self, cfg: Dict[str, Any])`

### `sector_masks(self) -> Dict[str, np.ndarray]`

### `scores(self, ra: np.ndarray, learn: bool = True) -> Optional[Dict[str, Tuple[float, int]]]`

RA view → {sector: (snr_db, range_row)}; None while warming up.

### `row_to_m(self, row: float) -> float`

**Internal methods**

### `_bg(self) -> Optional[np.ndarray]`

## class `TaskModelHub`

Runs the active model per task and owns calibration sessions.

### `__init__(self, state_dir: Path, config: Optional[Callable[[], Dict[str, Any]]] = None, device_id: str = '')`

### `selection(self) -> Dict[str, Any]`

### `set_active(self, task: str, model: str) -> Dict[str, Any]`

### `step(self, window: Any, long_window: Optional[Callable[[], Any]] = None, now: Optional[float] = None) -> List[Dict[str, Any]]`

Consume a synchronized window; return prediction dicts
(``task``, ``label``, ``confidence``, ``model``, ``scores``, ``meta``).

### `zone_threshold(self, zone: str) -> float`

Occupied SNR threshold for a 6-section zone. Per-zone overrides
(``cal["zone_thresholds"]``) fall back to the sector threshold.

### `set_thresholds(self, sectors: Optional[Dict[str, float]] = None, zones: Optional[Dict[str, float]] = None, r_th_m: Optional[float] = None) -> Dict[str, Any]`

Easy threshold setting from the room1 screen — per-sector and/or
per-zone occupied thresholds plus the near/far range boundary.

### `sensing_snapshot(self, window_s: float = 2.5) -> Dict[str, Any]`

Live per-direction signal + per-zone occupancy for the room1
device screen: sector SNR vs threshold, range band → 6 zones.

### `sensing_history(self, window_s: float = 3600.0) -> Dict[str, Any]`

Decimated per-sector SNR history for the home timeline graph:
``{points: [{ts, L, M, R}], thresholds, r_th_m}``.

### `on_observation(self, obs: Dict[str, Any], now: Optional[float] = None) -> Optional[Dict[str, Any]]`

### `calibration_status(self) -> Dict[str, Any]`

### `start_calibration(self, kind: str, steps: Optional[List[Dict[str, Any]]] = None, sources: Optional[List[str]] = None) -> Dict[str, Any]`

### `step_calibration(self, label: str, action: str) -> Dict[str, Any]`

### `finish_calibration(self) -> Dict[str, Any]`

**Internal methods**

### `_read_json(path: Path, default: Any) -> Any`

`@staticmethod`

### `_write_json(self, path: Path, data: Any) -> None`

### `_load_model(self, name: str)`

### `_seed_rf_radar(self)`

### `_save_model(self, name: str, obj: Any) -> None`

### `_sensing_cfg(self) -> Dict[str, Any]`

### `_samples_by_type(window: Any) -> Tuple[List[Any], Dict[str, List[Any]]]`

`@staticmethod`

### `_csi_sides(self, csi: Dict[str, List[Any]]) -> Dict[str, str]`

### `_csi_energy(self, csi: Dict[str, List[Any]]) -> Dict[str, Any]`

### `_presence_label_hint(self) -> Optional[str]`

### `_thresholds(self) -> Dict[str, float]`

### `_zone_band_row(self, band: str) -> float`

### `_radar_summary(self, now: float) -> Optional[Dict[str, Any]]`

### `_run_presence(self, feats, energy, long_window, now) -> Optional[Dict[str, Any]]`

### `_presence_rf_radar(self, now: float) -> Dict[str, Any]`

### `_presence_heavy(self, long_window, now) -> Dict[str, Any]`

### `_record_track(self, sample: Any) -> None`

Capture the example_2 persistence tracker's Cartesian location from
a radar_frame payload: ``location`` is [fwd_m, lat_m] sensor-local,
``detection.detected`` is the SNR-gated + persistence-confirmed flag.

### `_track_summary(self, now: float, window_s: float = 2.5) -> Optional[Dict[str, Any]]`

Median tracked position over the window → geometric zone.

Sector: bearing vs the ±theta_s boundaries the SNR masks use (negative
bearing = left, matching ``_ANGLES``); ``swap_lr`` mirrors installs.
Band: forward range vs ``r_th_m`` with the usual hysteresis.

### `_band(self, range_m: float) -> str`

### `_zone_vector(self, feats, energy) -> Optional[List[float]]`

### `_run_zone(self, feats, energy, presence, now) -> Optional[Dict[str, Any]]`

### `_fused_activity(self, now: float, window_s: float = 2.0) -> Optional[Dict[str, Any]]`

Watch + necklace IMU fusion: when ≥2 subjects report fresh
windows, combine their features (mean) into one activity
prediction — more robust than either device alone.

### `_rules(self) -> Dict[str, float]`

### `_run_activity(self, subject: str, f: Dict[str, float], now: float) -> Dict[str, Any]`

### `_record_room_sample(self, feats, energy, now) -> None`

### `_record_activity_sample(self, subject: str, f: Dict[str, float], now: float) -> None`

### `_apply_empty(self, s: Dict[str, Any]) -> Dict[str, Any]`

EMPTY step → calibrated background + per-sector SNR thresholds.

Applied as soon as the EMPTY step stops so the zone steps that
follow are scored against the same background used at inference.

### `_finish_room(self, s: Dict[str, Any]) -> Dict[str, Any]`

### `_finish_activity(self, s: Dict[str, Any]) -> Dict[str, Any]`

## Functions

### `decode_views(payload: Any) -> Optional[np.ndarray]`

radar payload → (4, 24, 24) float32 log1p views, or None.

### `radar_window_features(frames: List[Tuple[np.ndarray, float]]) -> Optional[Dict[str, float]]`

5 s radar window → the frozen radar-repo feature row.

Mirrors ``radar/E1/extract_multilink.extract_radar`` (per-window sum,
sum-of-squares, abs frame-diff) and ``E1/features._radar_window_feats``
(per-view mean / p90 / std p90 / mean delta / peak + SNR mean/max), the
inputs ``E2/outputs/frozen/RF__radar.joblib`` was trained on.

### `csi_amplitude(payload: Any) -> Optional[np.ndarray]`

csi_raw payload → per-subcarrier amplitude.

### `link_energy(amps: List[np.ndarray]) -> float`

Temporal coefficient of variation of the mean amplitude (motion ↑).

### `imu_features(value: Dict[str, Any]) -> Optional[Dict[str, float]]`

imu.window.v1 value → window features (g units).
