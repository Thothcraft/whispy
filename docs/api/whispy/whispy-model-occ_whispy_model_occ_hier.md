# `whispy-model-occ.whispy_model_occ.hier`

<small>`whispy-model-occ/whispy_model_occ/hier.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy-model-occ/whispy_model_occ/hier.py)</small>

``occ-rf-hier`` — the icc_multimodal2 paper's best model, ported.

Fifteen-second windows; each window carries the paper's descriptor set:

* physical descriptors — CSI ``csi_amp_{mean,std,q90},
  csi_rv_{mean,q90,max}, csi_tv, csi_dop_frac`` (8) and radar
  ``snr_{mean,max}`` + ``{rd,ra,re,xy}_{mean,p90,std90,delta,peak}``
  (22), each computed per five-second block then averaged across the
  window's three blocks;
* hierarchical PCA (10 per modality) — level 1 projects each second
  through the training-fitted bases (CSI 104-d dots, radar 576-d mean
  RD map), level 2 is a two-component PCA on five-second level-1
  trajectories, level 3 a two-component PCA on the window's three
  level-2 pairs; the window gets level-1 and level-2 mean/std plus
  level-3 coordinates.

Late fusion averages the seed-matched CSI and radar RF probabilities
(paper's best view: .975 multilink test minute accuracy); ``view``
config also exposes ``csi``, ``radar`` and ``early`` (GBM early
fusion). Weights ship in ``models/hier_late.joblib`` — trained on the
balanced train split, thresholds tuned on validation — and
``calibrate()`` re-tunes the cutoff on new data (labeled → balanced-
accuracy sweep; unlabeled → the paper's kmeans/median rules).

**`_BUNDLE`** = `Path(__file__).resolve().parent / 'models' / 'hier_late.joblib'`

**`_CAL_FILE`** = `Path.home() / '.whispy' / 'occ_hier_calibration.json'`

**`SEED`** = `42`

**`N_SUB`** = `52`

**`CSI_SUBCARRIER_MASK`** = `np.array([False] * 6 + [True] * 26 + [False] + [True] * 26 + [False] * 5, dtype=bool)`

**`MIN_COV`** = `0.8`

**`MIN_SEC_FRAMES`** = `8`

**`MIN_RADAR_FRAMES_5S`** = `5`

**`RV_W_FRAC`** = `0.2`

**`BLOCKS_PER_WIN`** = `WIN // BLOCK`

**`MOD_COLS`** = `{'csi': slice(1, 3), 'rad': slice(4, 6)}`

**`CSI_PHYS`** = `['csi_amp_mean', 'csi_amp_std', 'csi_amp_q90', 'csi_rv_mean', 'csi_rv_q90', 'csi_rv_max', 'csi_tv', 'csi_dop_frac']`

**`VIEW_NAMES`** = `('rd', 'ra', 're', 'xy')`

**`_DESC`** = `('mean', 'p90', 'std90', 'delta', 'peak')`

**`RADAR_PHYS`** = `['snr_mean', 'snr_max'] + [f'{v}_{s}' for v in VIEW_NAMES for s in _DESC]`

**`CSI_ALL`** = `CSI_PHYS + hier_cols('csi')`

**`RAD_ALL`** = `RADAR_PHYS + hier_cols('rad')`


## class `SecondGrid`

Per-second products for one capture/window span.

csi:   ok, dots (104), a90, rv (3), tv, dopf  — index = second
radar: rsec, vsec (4,24,24), plus frame lists (ts, views, snr) for
       the 5-s physical descriptors.

### `__init__(self)`

### `add_csi(self, sec: int, rec: Dict[str, Any])`

### `add_radar(self, sec: int, views: np.ndarray, snr: float, t_rel: float)`

### `csi_arrays(self, nsec: int)`

### `radar_arrays(self, nsec: int)`

## class `OccHierModel(Processor)`

15-s hierarchical-PCA occupancy model (icc_multimodal2 v3).

``view`` config picks the reported view: ``late`` (default — RF
late probability fusion, the paper's best), ``csi``, ``radar`` or
``early`` (GBM early fusion).

- **`VIEWS`** = `('late', 'csi', 'radar', 'early')`

### `__init__(self, config: Optional[Dict[str, Any]] = None)`

### `metadata(self) -> ProcessorMeta`

### `configure(self, config: Dict[str, Any]) -> None`

### `features(self, window: SensorWindow)`

SensorWindow -> per-view feature vectors + detail.

### `proba(self, window: SensorWindow)`

### `predict(self, window: SensorWindow) -> Prediction`

### `calibrate(self, probs, labels = None, method: str = 'auto', persist: bool = True, csi_sid: Optional[str] = None, radar_sid: Optional[str] = None) -> Dict[str, Any]`

Re-tune the decision threshold on new data.

``labels`` given (0/1 per probability) → supervised sweep for
max balanced accuracy (the frozen_v3 ``fit_threshold`` rule —
ties break toward 0.5). Without labels the paper's unsupervised
rules apply: exact 1-D two-means ('kmeans') or the median.
Persists per user + CSI/radar sensor pair.

**Internal methods**

### `_load(self)`

### `_resolve_threshold(self, csi_sid: str, radar_sid: str) -> float`

### `_proba_view(self, feats, view) -> float`

Mean seed probability for one view; NaN-safe via per-view
fill/scaler.

### `_cal_key(self, csi_sid = None, radar_sid = None) -> str`

### `_load_calibration(self, csi_sid, radar_sid)`

### `_save_calibration(self, rec, csi_sid, radar_sid) -> None`

## Functions

### `hier_cols(mod)`

### `csi_amplitude(payload: Dict[str, Any]) -> Optional[np.ndarray]`

csi_raw payload -> complex64 (52,) amplitude-capable IQ vector.

### `radar_views(payload: Dict[str, Any])`

radar payload -> (views (4,24,24) f32, snr) or None.

### `rollvar(x: np.ndarray, w: int) -> np.ndarray`

### `build_seconds(csi_samples, radar_samples, t0: float, nsec: int) -> SecondGrid`

Bucket bound samples into per-second products.

csi_samples/radar_samples are SensorSample-like objects exposing
``.timestamp`` and ``.payload``; plain (timestamp, payload) tuples
work too for replay tooling.

### `joint_dots(csi, radar, nsec: int, level1) -> np.ndarray`

(nsec, 7) rows [ok, c_pc1..3, r_pc1..3]; ok = csi AND radar.

### `window_hier(dots: np.ndarray, cols, start: int, h) -> np.ndarray`

Ten hierarchical values for one 15-s window (frozen_v3
window_vector).

### `window_features(grid: SecondGrid, nsec: int, level1, hierarchy, start: int) -> Dict[str, np.ndarray]`

One 15-s window starting at second ``start`` ->
{'csi': 18 feats, 'radar': 32 feats, 'early': 50 feats}.

## Internal functions

### `_flush_second(rows: List[np.ndarray]) -> Optional[Dict[str, Any]]`

### `_project(sc, pca, X)`

### `_block5(a, cols, start)`

### `_level2(blocks, h)`

### `_level3_input(l2)`

### `_mean_std(points, min_points)`

### `_csi_5s(csi, s0: int, s1: int) -> np.ndarray`

### `_radar_5s(frames, t_lo: float, t_hi: float) -> np.ndarray`

22 radar descriptors for frames inside [t_lo, t_hi).
