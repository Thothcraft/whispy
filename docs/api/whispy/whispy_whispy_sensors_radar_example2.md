# `whispy.whispy.sensors.radar.example2`

<small>`whispy/whispy/sensors/radar/example2.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/sensors/radar/example2.py)</small>

DreamHAT (BGT60TR13C) localization — the official MMW-HAT Example 2 pipeline.

Ported from the DreamRF MMW-HAT-Release ``example_2_track`` scripts
(``internal/fft_spectrum.py``, ``internal/doppler.py``, ``internal/DBF.py``,
``signal_proc.py``) which carry the Infineon BSD licence and are already
vendored under ``thothcraft-iot/firmware/room-node/WS/MMW-HAT``. The port
drops the GUI/UDP machinery and the scipy dependency (the Blackman-Harris
windows are computed in closed form) but keeps the signal chain identical:

    raw ADC frame (rx × chirps × samples)
        → per-antenna MTI + range FFT + Doppler FFT   (DopplerAlgo)
        → digital beamforming across 3 RX antennas     (DBF)
        → range×azimuth energy map
        → dead-zone crop + argmax + SNR gate vs median noise floor
        → persistence: min consecutive frames + max position jump
        → polar → Cartesian location + decaying occupancy map

This is the pipeline that produces *real* x/y localisation. The legacy
adapter payload reshaped raw FFT magnitudes into a grid labelled ``xy_map``
— bin indices, not metres — which is what consumers rendered as a heat map.

## class `DopplerAlgo`

Range-Doppler map for one antenna (official example 2, MTI included).

### `__init__(self, radar_config: Dict[str, Any], num_ant: int, mti_alpha: float = 0.8)`

### `compute_doppler_map(self, data: np.ndarray, i_ant: int) -> np.ndarray`

## class `DBF`

Digital beamforming — steering vectors at d=λ/2 (official example 2).

### `__init__(self, num_antennas: int, num_beams: int = 27, max_angle_degrees: float = 45, d_by_lambda: float = 0.5)`

### `run(self, range_doppler: np.ndarray) -> np.ndarray`

## class `SigProc`

Official Example 2 tracker: frame → (xy map, location [fwd, lat] m, score).

### `__init__(self, processing_config: Dict[str, Any], radar_config: Dict[str, Any])`

### `range_angle_map(self, frame: np.ndarray) -> np.ndarray`

### `target_validation(self, beam_range_energy, range_idx, angle_idx)`

### `target_detection(self, beam_range_energy)`

### `update(self, frame: np.ndarray)`

## Functions

### `fft_spectrum(mat: np.ndarray, range_window: np.ndarray) -> np.ndarray`

Per-chirp range FFT with DC removal + windowing (official Step 1–4).

### `range_angle_map_2_x_y_map_binary(polar_image, r, theta, x, y, sz)`

### `frame_payload(frame: np.ndarray, sigproc: SigProc, map_rows: int = 24, map_cols: int = 24) -> Dict[str, Any]`

One ADC frame → payload fields carrying the official Example 2 output.

Returns the *real* range×azimuth energy map (``xy_map``), the tracked
target ``location`` in metres (sensor-local: [forward, lateral]), the
persistence ``score``, ``detection`` diagnostics, the axis metadata
consumers need to scale the map, plus a sparse Cartesian occupancy map.

### `load_radar_config_from_settings(settings_path: str) -> Dict[str, Any]`

Parse a BGT60TR13C settings JSON (Radar Fusion GUI export).

### `create_sigproc(radar_config: Dict[str, Any], processing_config: Optional[Dict[str, Any]] = None, processing_config_path: Optional[str] = None) -> SigProc`

Build the stateful Example 2 tracker for one open radar handle.

## Internal functions

### `_blackmanharris(n: int) -> np.ndarray`

Four-term Blackman-Harris window — same coefficients scipy uses.

### `_downsample(m: np.ndarray, rows: int, cols: int) -> List[List[float]]`

Block-average a 2-D map down to rows×cols for the wire.

### `_sparse(m: np.ndarray, cap: int = 400) -> List[List[float]]`

Non-zero cells of a decayed binary map → [[row, col, value], …].
