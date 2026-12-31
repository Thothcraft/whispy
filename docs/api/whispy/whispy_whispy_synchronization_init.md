# `whispy.whispy.synchronization`

<small>`whispy/whispy/synchronization/__init__.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/synchronization/__init__.py)</small>

Multi-sensor window synchronization.

Builds :class:`~whispy.contracts.SensorWindow` objects from a set of
:class:`~whispy.streams.SampleStream` buffers. Missing and stale
modalities are recorded explicitly (§15, §47) — a fusion processor can
never mistake absent data for valid zeros.

## class `WindowSynchronizer`

Cuts synchronized windows across named sample streams.

Parameters
----------
streams:
    Mapping of sensor_id → SampleStream.
expected:
    Sensor ids that *should* be present. Streams not in ``streams``
    are reported ``missing``; streams whose newest sample is older
    than ``stale_after_s`` are reported ``stale``.
stale_after_s:
    Age threshold for the stale marker.

### `__init__(self, streams: Mapping[str, SampleStream], expected: Optional[List[str]] = None, stale_after_s: float = 5.0) -> None`

### `add_stream(self, sensor_id: str, stream: SampleStream) -> None`

### `remove_stream(self, sensor_id: str) -> None`

### `cut(self, start: float, end: float, now: Optional[float] = None) -> SensorWindow`

Produce a window for [start, end] with modality markers.

### `rolling(self, duration_s: float, now: Optional[float] = None) -> SensorWindow`

Cut a trailing window of ``duration_s`` ending now.
