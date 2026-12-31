# `whispy-model-occ.whispy_model_occ.resampler`

<small>`whispy-model-occ/whispy_model_occ/resampler.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy-model-occ/whispy_model_occ/resampler.py)</small>

Guaranteed-rate CSI resampler — magnitude-only port of the upstream
WiFiSensing ``CSI_Loader._resample_equal_intervals`` used verbatim by the
ICC occupancy pipeline (``run_csi_100hz.load_resampler``).

Semantics preserved exactly:
  * fixed ``guaranteed_sr`` Hz grid anchored at the first timestamp
  * samples in the same 1/sr bin are averaged
  * empty bins are linearly interpolated between populated bins
    (edge slots clamp to the nearest populated bin)

**`GUARANTEED_SR`** = `100.0`


## Functions

### `resample(amplitude: np.ndarray, times_seconds: np.ndarray, sr: float = GUARANTEED_SR)`

Resample amplitude to an equal ``sr`` Hz grid.

Parameters
----------
amplitude : (n, k) float array — CSI magnitudes.
times_seconds : (n,) float — epoch or relative timestamps (seconds).

Returns
-------
(values, times, samples_per_bin, stats)
    values : (n_out, k) float64 resampled magnitudes
    times  : (n_out,) float64 grid timestamps (same epoch as input)
    samples_per_bin : (n_out,) int64 raw samples per output bin
    stats : dict of upstream resampling statistics

### `verify() -> None`

Upstream self-check (identical to run_csi_100hz.verify_resampler).
