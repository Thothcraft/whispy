# `thoth.calibration`

<small>`thoth/calibration.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/calibration.py)</small>

Labeled descriptor calibrations — measured per-sensor baselines.

A calibration answers "what does <label> look like to this node's
sensors?" — e.g. ``sleep``, ``empty_room``, ``away``. It stores the same
physical-descriptor stats the context builder consumes (per-field
mean/std/min/max, scan emitters, on-demand fields) so agents can compare
a live window against a measured baseline instead of a fixed threshold.

Docs are plain JSON under ``~/.thoth/calibration/<label>.json`` and are
uploaded to Brain so the same baselines reach the context/chat agents.

    {"format": "calibration/v1", "label": "sleep",
     "device_id": "…", "capture_id": "…",
     "started_at": …, "stopped_at": …, "duration_s": 1200.0,
     "sensors": {"radio-cacd": {"type": "radio_env", "n": 240,
                               "fields": {…}, "scan": {…}}}}

**`FORMAT`** = `'calibration/v1'`


## Functions

### `calibration_dir() -> Path`

### `list_calibrations() -> List[Dict[str, Any]]`

### `get(label: str) -> Optional[Dict[str, Any]]`

### `delete(label: str) -> bool`

### `save(doc: Dict[str, Any]) -> Dict[str, Any]`

### `build_from_capture(capture_dir: Path, manifest: Dict[str, Any], label: str, *, extra_sections: Optional[Dict[str, Any]] = None) -> Dict[str, Any]`

Per-sensor descriptor stats over one capture's JSONL files.

Reuses whispy's ``sensor_descriptor`` at ``full`` detail — the
calibration baseline is literally the same shape the context agent
sees live, so comparisons are apples-to-apples.

## Internal functions

### `_slug(label: str) -> str`

### `_path(label: str) -> Path`

### `_pcm_stats(capture_dir: Path, pcm_files: List[str]) -> Optional[Dict[str, Any]]`

Audio level stats over the capture's PCM blobs — per-chunk
RMS in dBFS plus absolute int16 amplitude stats, matching the
``value``/``level_dbfs`` field shape mic descriptors emit live.

### `_sample_from_row(row: Dict[str, Any], device_id: str)`
