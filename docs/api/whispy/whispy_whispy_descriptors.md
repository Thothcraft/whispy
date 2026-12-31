# `whispy.whispy.descriptors`

<small>`whispy/whispy/descriptors.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/descriptors.py)</small>

Physical descriptors — compact, JSON-safe summaries of a SensorWindow.

Descriptors are what leaves a node for context building: per-sensor
statistics, never raw frames. They are heterogeneous by design (radar
SNR, CSI amplitude variance, RSSI sightings, IMU energy, audio level…)
and share one shape so an LLM context builder can compare them:

    {"<sensor_id>": {"type": "radar", "n": 50, "rate_hz": 10.0,
                     "age_s": 0.1, "fields": {"snr_db": {"mean": …,
                     "std": …, "min": …, "max": …}}, "scan": {...}}}

Detail levels:

* ``minimal``      — type, n, rate, age only.
* ``descriptors``  — + numeric field statistics (default).
* ``full``         — + radio scan summaries (top emitters, beacons).

Field coverage is deliberately wide: radar/CSI drivers carry the
occupancy signal in PCA components, FFT band energies, doppler bins and
subcarrier spreads — anything named like a physical feature is kept
(sample metadata included) up to ``MAX_FIELDS``; array payloads emit
both ``<k>_mean`` and ``<k>_std`` so a per-subcarrier/vector spread
survives the mean-collapse.

**`DETAIL_LEVELS`** = `('minimal', 'descriptors', 'full')`

**`MAX_FIELDS`** = `24`

**`MAX_VECTOR`** = `4096`

**`MAX_EMITTERS`** = `8`

**`_SCAN_TYPES`** = `{'ble_scan', 'wifi_scan'}`

**`_META_FIELD_KEYS`** = `{'snr_db', 'rssi', 'snr_f', 'level_db', 'confidence', 'temperature', 'amplitude_var', 'phase_var', 'doppler', 'doppler_h`

**`_META_FIELD_TOKENS`** = `('pca', 'fft', 'var', 'doppler', 'csi', 'amplitude', 'phase', 'subcarrier', 'range', 'snr', 'energy', 'spectral', 'eigen`


## Functions

### `sensor_descriptor(samples: List[SensorSample], *, detail: str = 'descriptors', now: Optional[float] = None) -> Dict[str, Any]`

### `window_descriptors(window: SensorWindow, detail: str = 'descriptors', now: Optional[float] = None) -> Dict[str, Any]`

Per-sensor physical descriptors for one synchronized window.

## Internal functions

### `_is_field_metadata(key: Any) -> bool`

### `_stats(xs: List[float]) -> Dict[str, float]`

### `_numeric(v: Any) -> Optional[float]`

### `_flatten_numbers(v: Any, out: List[float]) -> None`

### `_fields(samples: Iterable[SensorSample]) -> Dict[str, List[float]]`

Numeric leaves per field name across samples (dict payloads one
level deep; array payloads → ``value``, plus ``magnitude`` for
3-vectors such as IMU).

### `_emitters(samples: Iterable[SensorSample]) -> Dict[str, Any]`

Radio scan summary: unique emitters, strongest, decoded beacons.
