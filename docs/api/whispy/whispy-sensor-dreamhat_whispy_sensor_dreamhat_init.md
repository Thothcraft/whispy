# `whispy-sensor-dreamhat.whispy_sensor_dreamhat`

<small>`whispy-sensor-dreamhat/whispy_sensor_dreamhat/__init__.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy-sensor-dreamhat/whispy_sensor_dreamhat/__init__.py)</small>

DreamHAT radar adapter — wraps the existing BGT60TR13C stack.

This adapter deliberately does **not** rewrite the low-level radar code.
It wraps the proven pipeline (``ifxradarsdk`` frame capture +
``RadarProcessor`` numpy FFT, as in ``thoth/dl/radar_processor.py``)::

    existing DreamHAT code (ifxradarsdk + RadarProcessor)
        ↓
    DreamHatRadarAdapter
        ↓
    radar SensorDescriptor  (radar-<hash>, stable)
        ↓
    SensorHandle
        ↓
    SensorSample  {encoding: radar_frame, snr_db, range_profile, ...}

Discovery returns ``[]`` when ``ifxradarsdk`` is absent or no shield is
attached — the Pi 5 reports no radar rather than a fake one.

**`HARDWARE_ID`** = `'rpi-dreamhat-bgt60tr13c'`


## class `_RadarHandle(SensorHandle)` *(internal)*

Streams processed radar frames (SNR + range profile) per frame.

### `__init__(self, descriptor: SensorDescriptor, config: Optional[Dict[str, Any]] = None)`

### `info(self)`

`@property`

### `descriptor(self) -> SensorDescriptor`

`@property`

### `stream(self, max_samples: Optional[int] = None) -> Iterator[SensorSample]`

### `latest(self) -> Optional[SensorSample]`

### `close(self) -> None`

**Internal methods**

### `_open(self) -> None`

### `_frame_payload(self, frame) -> Dict[str, Any]`

One radar frame → normalized payload with SNR + range profile.

## class `DreamHatRadarAdapter(SensorAdapter)`

Discovers the DreamHAT BGT60TR13C shield on this host.

### `__init__(self)`

### `metadata(self) -> SensorMeta`

### `discover(self) -> List[SensorDescriptor]`

### `connect(self, descriptor: SensorDescriptor, config: Optional[Dict[str, Any]] = None) -> _RadarHandle`

### `health(self) -> HealthReport`

### `close(self) -> None`

## Internal functions

### `_sdk()`

### `_radar_present() -> bool`
