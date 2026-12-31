# `whispy-model-occ.whispy_model_occ.features`

<small>`whispy-model-occ/whispy_model_occ/features.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy-model-occ/whispy_model_occ/features.py)</small>

5-second window features for the ICC RF-MoE occupancy model.

Exact reimplementation of ``occupancy_pipeline.minute_windows`` (E2):
the CSI block is verified against the paper's ``features_5s.csv`` to
float16 tolerance; the radar block consumes the ``views``
(rd/ra/re/xy 24x24 log1p power maps) + ``snr_f`` produced by
``whispy_sensor_mmwhat.dsp.frame_views`` — the same math the pipeline
applied to recorded raw frames.

Layout (positions match the pipeline's FUSION_COLS):
  CSI_COLS   = csi_amp_{mean,std,q90}, csi_rv_{mean,q90,max},
               csi_pcv{1..3}, csi_ok                      (10)
  RADAR_COLS = snr_{max,mean}, rad_pcv{1..3},
               <view>_{mean,p90,std90,delta,peak} x4, rad_ok (26)

**`SEC_HZ`** = `100`

**`N_SUB`** = `52`

**`WIN_S`** = `5`

**`ROLL_W`** = `20`

**`MIN_COV`** = `0.8`

**`MIN_RADAR_FRAMES`** = `5`

**`CSI_AMP`** = `['csi_amp_mean', 'csi_amp_std', 'csi_amp_q90']`

**`CSI_RV`** = `['csi_rv_mean', 'csi_rv_q90', 'csi_rv_max']`

**`CSI_PCV`** = `['csi_pcv1', 'csi_pcv2', 'csi_pcv3']`

**`CSI_COLS`** = `CSI_AMP + CSI_RV + CSI_PCV + ['csi_ok']`

**`VIEW_NAMES`** = `('rd', 'ra', 're', 'xy')`

**`_DESC`** = `('mean', 'p90', 'std90', 'delta', 'peak')`

**`RADAR_COLS`** = `['snr_max', 'snr_mean', 'rad_pcv1', 'rad_pcv2', 'rad_pcv3'] + [f'{v}_{s}' for v in VIEW_NAMES for s in _DESC] + ['rad_ok`

**`FUSION_COLS`** = `CSI_COLS + RADAR_COLS`

**`CSI_MASK`** = `np.array([False] * 6 + [True] * 26 + [False] + [True] * 26 + [False] * 5, dtype=bool)`


## Functions

### `csi_amplitude(sample) -> Optional[np.ndarray]`

SensorSample payload -> (52,) amplitude vector or None.

### `rollvar(x: np.ndarray, w: int = ROLL_W) -> np.ndarray`

Causal trailing variance along axis 0 — pipeline's _rollvar
verbatim ((T,S) -> (T,S)).

### `interp_seconds(mat: np.ndarray, ok: np.ndarray) -> Optional[np.ndarray]`

Linear interpolation of invalid seconds — pipeline's
_interp_seconds (clamps at the context edges).

### `ffill_rows(rows: np.ndarray) -> Optional[np.ndarray]`

Pipeline's _ffill_rows: each row takes the *next* fully-finite row
(searchsorted picks the nearest valid index at-or-after), edge rows
clamp to the nearest valid.

### `csi_window_features(blocks_ctx: List[Optional[np.ndarray]], dots_ctx: np.ndarray, ok_ctx: np.ndarray, pca_mean: np.ndarray, pca_comp: np.ndarray, n_win: int = WIN_S) -> np.ndarray`

### `radar_window_features(views: np.ndarray, snr: np.ndarray, rd_sec_ctx: np.ndarray, sec_has_radar_ctx, pca_rad = None, n_win: int = WIN_S, min_frames: int = MIN_RADAR_FRAMES) -> np.ndarray`

views (n,4,24,24), snr (n,) for frames *inside* the window;
rd_sec_ctx (M,576) per-second mean-RD rows + sec_has_radar_ctx (M,)
covering >= n_win seconds ending at the window's last second
(context mimics the paper's minute-level interpolation).

### `fusion_window(csi_x: np.ndarray, rad_x: np.ndarray) -> np.ndarray`

CSI_COLS ++ RADAR_COLS (FUSION_COLS order).
