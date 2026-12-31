# `whispy.whispy.sensors.system.telemetry`

<small>`whispy/whispy/sensors/system/telemetry.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/sensors/system/telemetry.py)</small>

Host system telemetry driver — CPU, memory, battery.

Works on any computer (Windows/macOS/Linux/Pi). Uses ``psutil`` when
installed; otherwise emits a minimal ``os``-based load sample so the
contract still produces real measurements.

## class `SystemTelemetryDriver(SensorDriver)`

Streams host telemetry samples (cpu_percent, mem_percent, ...).

- **`_APPS_INTERVAL_S`** = `15.0`
- **`_APPS_MAX`** = `12`

### `__init__(self) -> None`

### `metadata(self) -> SensorMeta`

### `discover(self) -> List[Dict[str, Any]]`

### `open(self, config: Optional[Dict[str, Any]] = None) -> None`

### `stream(self) -> Iterator[SensorSample]`

### `health(self) -> HealthReport`

### `close(self) -> None`

**Internal methods**

### `_read_apps(self, psutil: Any) -> List[Dict[str, Any]]`

Top processes by CPU — process NAMES only (no cmdline, which
can carry args/secrets). This is how 'is Windsurf open' reaches
evidence: {name, cpu, count} rows, refreshed slowly.

### `_read(self) -> Dict[str, Any]`
