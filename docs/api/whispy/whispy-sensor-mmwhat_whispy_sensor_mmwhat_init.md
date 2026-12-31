# `whispy-sensor-mmwhat.whispy_sensor_mmwhat`

<small>`whispy-sensor-mmwhat/whispy_sensor_mmwhat/__init__.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy-sensor-mmwhat/whispy_sensor_mmwhat/__init__.py)</small>

MMW-HAT radar adapter — BGT60TR13C driven by the custom spidev stack.

Unlike :mod:`whispy_sensor_dreamhat` (which wraps ``ifxradarsdk``), the
MMW-HAT uses its own Python driver (``BGT60TR13C``) that bit-bangs the chip
over ``spidev`` plus two GPIOs (reset/IRQ) and publishes complete frames on
a queue. The driver and the ``radar_config`` register/settings pairs are
**vendored inside this package**, so ``pip install whispy-sensor-mmwhat``
is all that is needed — detection is purely by hardware probe (chip id
over SPI, which only succeeds on an RPi with the shield attached).

An external ``MMW-HAT-Release`` tree can still be used as an override —
for development configs or an updated driver — via ``WHISPY_MMWHAT_DIR``
or the ``release_dir``/``config_dir`` config keys::

    WHISPY_MMWHAT_DIR=/home/gad/Desktop/thoth/WS/MMW-HAT/MMW-HAT-Release

    payload = {"encoding": "radar_frame", "shape": [3, 64, 128],
               "snr_db": ..., "range_profile": [...], "xy_map": [[...]]}

``discover()`` returns ``[]`` when ``spidev`` or the shield is absent.

**`HARDWARE_ID`** = `'mmwhat-bgt60tr13c'`

**`ENV_RELEASE_DIR`** = `'WHISPY_MMWHAT_DIR'`

**`_REG_CFG_RE`** = `re.compile('BGT60TR13C_export_registers_\\d{8}-\\d{6}\\.txt')`

**`_SETTINGS_RE`** = `re.compile('BGT60TR13C_settings_\\d{8}-\\d{6}\\.json')`

**`_DEFAULT_RELEASE_DIRS`** = `('~/Desktop/thoth/WS/MMW-HAT/MMW-HAT-Release', '~/Desktop/MMW-HAT/MMW-HAT-Release', '~/MMW-HAT-Release', '/opt/mmwhat/MM`

**`_DEFAULT_CONFIG_NAME`** = `'config_3rx_3m'`

**`_PKG_CONFIG_BASE`** = `os.path.join(os.path.dirname(os.path.abspath(__file__)), 'radar_config')`


## class `_MmwhatHandle(SensorHandle)` *(internal)*

Streams decoded radar frames straight off the driver's queue.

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

## class `MmwhatRadarAdapter(SensorAdapter)`

Discovers the MMW-HAT BGT60TR13C shield on this host.

Requires an ``MMW-HAT-Release`` tree (``WHISPY_MMWHAT_DIR`` or the
default locations) plus ``spidev``/``gpiozero`` — absent hardware or
driver yields ``[]`` rather than a phantom sensor.

### `__init__(self, release_dir: Optional[str] = None, config_dir: Optional[str] = None)`

### `metadata(self) -> SensorMeta`

### `discover(self) -> List[SensorDescriptor]`

### `connect(self, descriptor: SensorDescriptor, config: Optional[Dict[str, Any]] = None) -> _MmwhatHandle`

### `health(self) -> HealthReport`

### `close(self) -> None`

**Internal methods**

### `_resolve(self) -> Tuple[Optional[str], Optional[str], Optional[Dict[str, Any]]]`

(release_dir, config_dir, radar cfg). release_dir may be None
when the vendored driver/config are used — that is the normal
zero-config path; an MMW-HAT-Release tree is only an override.

### `_probe_chip(self, release_dir: Optional[str]) -> bool`

## Internal functions

### `_release_candidates(explicit: Optional[str]) -> Iterator[str]`

### `_find_release_dir(explicit: Optional[str] = None) -> Optional[str]`

### `_load_driver(release_dir: Optional[str] = None)`

Return the ``BGT60TR13C`` driver class — vendored by default.

When ``release_dir`` points at an MMW-HAT-Release tree, its
``utility/BGT60TR13C.py`` is imported in place (the file does
``from utility.BGT60TR13C_CONST import *``; both modules are loaded
under a synthetic ``utility`` package so no ``sys.path`` mutation is
needed and the tree stays untouched). Otherwise the vendored
``whispy_sensor_mmwhat.driver`` is used.

### `_find_one(directory: str, pattern: re.Pattern) -> str`

### `_resolve_config_dir(release_dir: Optional[str], config_dir: Optional[str]) -> Optional[str]`

Pick a radar_config dir containing both register + settings files.

Resolution order: explicit ``config_dir`` → the override release tree
(when present) → the vendored ``radar_config`` shipped in this package.

### `_parse_radar_cfg(setting: Dict[str, Any]) -> Dict[str, Any]`

Chirp/frame geometry from a settings JSON (numba-free helper port).

### `_frame_size(setting: Dict[str, Any]) -> int`

Total ADC samples per frame (matches helper.calculate_frame_size).

### `_read_uint12(raw: bytes) -> Any`

### `_decode_frame(raw: bytes, cfg: Dict[str, Any]) -> Optional[Any]`

version|seq|len header + 12-bit data → [rx, chirps, samples] array.

### `_frame_payload(arr: Any, sigproc: Any = None) -> Dict[str, Any]`

One frame → normalized payload (same keys as the dreamhat adapter).
