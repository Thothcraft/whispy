# `whispy.whispy.sensors.fixture`

<small>`whispy/whispy/sensors/fixture.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/sensors/fixture.py)</small>

Deterministic recorded-fixture driver.

Architecture requirement (§30 exit gate): "unavailable physical sensors
have deterministic recorded fixtures." A ``FixtureDriver`` replays a
recorded sample sequence for any modality so tests and development work
without hardware.

## class `FixtureDriver(SensorDriver)`

Replays a deterministic sample sequence.

Config::

    {
        "sensor_type": "radar",
        "sensor_id": "radar-0",
        "device_id": "fixture-device",
        "sample_rate": 10.0,
        "payloads": [[1, 2, 3], [4, 5, 6]],   # cycled forever
        "realtime": false                     # sleep between samples
    }

### `__init__(self) -> None`

### `metadata(self) -> SensorMeta`

### `discover(self) -> List[Dict[str, Any]]`

### `open(self, config: Optional[Dict[str, Any]] = None) -> None`

### `stream(self) -> Iterator[SensorSample]`

### `health(self) -> HealthReport`

### `close(self) -> None`
