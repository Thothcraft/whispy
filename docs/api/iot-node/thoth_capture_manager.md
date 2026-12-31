# `thoth.capture.manager`

<small>`thoth/capture/manager.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/capture/manager.py)</small>

Capture lifecycle — a logical session, not loose files (§22).

A capture records timestamped SensorSamples for a set of sensors into
``~/.thoth/captures/<capture_id>/`` as JSONL, with a manifest describing
the session.

## class `CaptureManager`

- **`_EXT`** = `{'jpeg': 'jpg', 'png': 'png', 'pcm_s16le': 'pcm'}`

### `__init__(self, root: Optional[Path] = None)`

### `resolve_sensors(sensors: Optional[List[str]], available: List[str]) -> List[str]`

`@staticmethod`

Resolve a requested sensor list against the available ids.

An omitted/empty request means "all available sensors" (the CLI's
documented default). An explicit id that is not available raises
``ValueError`` so a typo never silently records nothing.

### `start(self, device_id: str, sensors: Optional[List[str]], available: Optional[List[str]] = None) -> Dict[str, Any]`

### `record(self, capture_id: str, sample: Any) -> None`

### `stop(self, capture_id: str) -> Optional[Dict[str, Any]]`

### `align_seconds(self, captures: List[str]) -> Dict[str, Any]`

Cross-device second-level alignment for a capture set.

Returns ``{epoch_second: {capture_id: {sensor_id: count}}}`` —
the union of each manifest's ``seconds`` index. Two devices that
recorded the same wall-clock second produce one key with both
devices' counts; samples themselves keep sub-second precision.

### `list(self) -> List[Dict[str, Any]]`

### `get(self, capture_id: str) -> Optional[Dict[str, Any]]`

### `add_label(self, capture_id: str, label: str, source: str = 'manual', start: Optional[float] = None, end: Optional[float] = None, confidence: Optional[float] = None, model_id: str = '') -> Optional[Dict[str, Any]]`

Append one label to the capture manifest.

``source`` records provenance: ``manual`` from the dashboard,
``auto`` from a model prediction. ``start``/``end`` scope the
label inside the capture; omitting them means "whole capture".

### `clear_labels(self, capture_id: str, source: Optional[str] = None) -> Optional[Dict[str, Any]]`

Remove labels; ``source`` filters which provenance to drop.

### `autolabel(self, capture_id: str, predictions: List[Dict[str, Any]]) -> Optional[Dict[str, Any]]`

Label the capture from predictions inside its time span.

Every prediction whose timestamp falls in [started_at, stopped_at]
becomes a ``source="auto"`` label. Idempotent: existing auto labels
are replaced, manual labels are preserved.

### `delete(self, capture_id: str) -> bool`

Remove a capture directory entirely. Active captures refuse.

### `export(self, capture_id: str) -> Optional[Path]`

Write ``<capture_id>.zip`` next to the capture dir; return its path.

**Internal methods**

### `_repair_orphans(self) -> None`

Daemon restarts leave manifests stuck at ``active`` although the
writer thread is gone — finalize them as interrupted so lists and
status reflect reality.

### `_dir(self, capture_id: str) -> Path`

### `_write_manifest(self, rec: Dict[str, Any]) -> None`
