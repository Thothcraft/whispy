# `whispy-sensor-mmwhat.whispy_sensor_mmwhat.dsp`

<small>`whispy-sensor-mmwhat/whispy_sensor_mmwhat/dsp.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy-sensor-mmwhat/whispy_sensor_mmwhat/dsp.py)</small>

Paper-faithful radar DSP for the MMW-HAT (BGT60TR13C) frame format.

Ports the per-frame view-map computation from the ICC multimodal
occupancy pipeline (``E2/occupancy_pipeline._radar_minute``) so that live
whispy payloads carry the exact same ``views`` (rd/ra/re/xy, 24x24,
log1p power) and clutter-masked ``snr_f`` the model was trained on.

Frame layout produced by the driver: ``(rx, chirps, samples) =
(3, 64, 128)`` uint12 ADC values packed 2-per-3-bytes behind a 12-byte
header (36864 payload bytes total).

**`VIEW_NAMES`** = `('rd', 'ra', 're', 'xy')`

**`_HANN_R`** = `np.hanning(128).astype(np.float32)`

**`_HANN_D`** = `np.hanning(64).astype(np.float32)`

**`_THETA`** = `np.deg2rad(np.linspace(-60, 60, 25))`

**`_PHASE`** = `np.exp(1j * np.pi * np.sin(_THETA)).astype(np.complex64)`

**`_RADIUS`** = `np.arange(64) / 63`

**`_IX`** = `np.clip(((_RADIUS[:, None] * np.sin(_THETA) + 1) / 2 * 23).round().astype(int), 0, 23)`

**`_IY`** = `np.clip((_RADIUS[:, None] * np.cos(_THETA) * 23).round().astype(int), 0, 23)`

**`_DC_ROWS`** = `(10, 14)`

**`_NEAR_RANGE`** = `2`


## Functions

### `read_uint12(raw: bytes) -> np.ndarray`

Packed 12-bit ADC words -> float32 samples.

### `decode_frame(raw: bytes) -> Optional[np.ndarray]`

Wire payload -> (rx, chirps, samples) float32 array or None.

### `frame_views(arr: np.ndarray) -> Dict[str, Any]`

(3, 64, 128) ADC frame -> paper view maps + clutter-masked SNR.

Returns {'views': (4,24,24) float32 [rd,ra,re,xy] log1p power,
         'snr': float dB}.

### `payload_views(arr: np.ndarray) -> Dict[str, Any]`

Encode views for the wire payload (compact float16 base64).

### `decode_views(payload: Dict[str, Any]) -> Optional[np.ndarray]`

Payload dict -> (4,24,24) float32 views or None.

## Internal functions

### `_zoom1(m: np.ndarray, zy: float, zx: float) -> np.ndarray`

Separable bilinear resize — replicates scipy.ndimage.zoom(order=1)
exactly (corner-aligned coords: out[i] samples in[i*(n-1)/(out-1)]).
