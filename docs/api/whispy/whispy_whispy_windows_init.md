# `whispy.whispy.windows`

<small>`whispy/whispy/windows/__init__.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/windows/__init__.py)</small>

Window feature extraction over SensorWindow samples.

``WindowFeatures`` exposes the scalar features rule processors reference
(``snr_mean``, ``radar_energy``, ``rms_accel`` …) computed from real
:class:`~whispy.contracts.SensorSample` payloads.

## class `WindowFeatures`

Derived scalar features over a SensorWindow.

Supported names:

- ``<sensor>_mean|std|max|min|energy|rms|peak_to_peak``
- ``snr_mean`` — mean over any SNR-bearing sensor (snr/radar_snr/radar)
- ``rms_accel`` — RMS over IMU accel vectors (payloads of len ≥ 3)
- direct scalars present in ``window.preprocessing`` or sample metadata

- **`_STAT_RE`** = `re.compile('(\\w+)_(mean|std|max|min|energy|rms|peak_to_peak)$')`

### `__init__(self, window: SensorWindow)`

### `feature(self, name: str) -> float`

**Internal methods**

### `_stat(vals: List[float], op: str) -> float`

`@staticmethod`

### `_rms_vectors(samples: List[SensorSample]) -> float`

`@staticmethod`

RMS magnitude across [x,y,z]-style payloads.

## Functions

### `resolve_sensor_id(window: SensorWindow, name: str) -> Optional[str]`

Resolve a modality/sensor name to a concrete sensor id in a window.

Manifests and rules reference modalities like ``radar``; windows key
samples by sensor id like ``radar-0``. Resolution order: exact id,
``<name>-*`` prefix, then a sample whose ``sensor_type`` matches.
Returns ``None`` when no sensor matches.

## Internal functions

### `_payload_array(sample: SensorSample)`

### `_flatten(samples: List[SensorSample]) -> List[float]`
