# `server.utils.capture_container`

<small>`server/utils/capture_container.py` · [source](https://github.com/Thothcraft/thothcraft-brain/blob/main/server/utils/capture_container.py)</small>

Safe readers for Thoth synchronized NPZ capture containers.

**`CONTAINER_SCHEMA`** = `'thoth-capture-npz/v1'`


## Functions

### `open_capture(content: bytes)`

Open an NPZ with pickle disabled; callers must close the result.

### `metadata(content: bytes) -> dict[str, Any]`

### `camera_frame(content: bytes, second_index: int) -> bytes | None`

### `csi_payload(content: bytes, second_index: int | None = None, limit: int = 2400) -> dict[str, Any]`

### `sensor_window(content: bytes, sensor: str, t0_ns: int | None = None, t1_ns: int | None = None) -> dict[str, Any]`

Slice a sensor's resampled fixed-Hz grid to a time window.

Returns the uniform grid timestamps, the ``real`` mask (measured vs held /
interpolated), and either interpolated values (csi/sense) or held source
indices (radar/camera). Raises ``KeyError`` for unknown sensors and
``ValueError`` when the container predates the resampled-grid schema.

### `sense_payload(content: bytes, second_index: int | None = None, limit: int = 3600) -> dict[str, Any]`

Parse Sense HAT JSON lines from the container into per-sample dicts.

## Internal functions

### `_blob_at(data: np.ndarray, offsets: np.ndarray, index: int) -> bytes`

### `_window_slice(grid_ts: np.ndarray, t0_ns: int | None, t1_ns: int | None) -> slice`
