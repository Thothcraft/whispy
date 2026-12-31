# `thoth.metadata`

<small>`thoth/metadata.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/metadata.py)</small>

Device metadata — inferred + manual halves (CONTRACT §1.1).

``GET /api/v1/metadata`` returns::

    {"inferred": {location, activity, battery, application},
     "manual":   {room_name, friendly_name, room_id}}

The **manual** half is user-set via PUT and persisted to
``~/.thoth/metadata.json``. The **inferred** half is refreshed
periodically by the daemon (``refresh_inferred``): geo via the node's own
public egress IP, activity from recent predictions, battery via
sysfs/Win32, foreground app where the OS exposes it — ``null``/empty when
the OS does not allow it.

**`MANUAL_KEYS`** = `('room_name', 'friendly_name', 'room_id')`

**`_IDLE_LABELS`** = `{'', 'empty', 'idle', 'quiet', 'none', 'unknown', 'unoccupied', 'no_face', 'vacant'}`

**`_ACTIVITY_WINDOW_S`** = `30.0`


## class `MetadataManager`

Inferred + manual device metadata (CONTRACT §1.1).

### `__init__(self, path: Optional[Path] = None)`

### `document(self) -> Dict[str, Any]`

### `inferred(self) -> Dict[str, Any]`

### `set_manual(self, fields: Mapping[str, Any]) -> Dict[str, Any]`

PUT /api/v1/metadata — body is a subset of the manual section.

### `refresh_inferred(self, predictions: Iterable[Mapping[str, Any]] = (), now: Optional[float] = None) -> Dict[str, Any]`

Recompute all inferred sections. Returns sections that changed.

Probing is best-effort: each probe failure leaves the previous
values untouched (or the null defaults) — an offline node still
serves a complete, honest document.

**Internal methods**

### `_load(self) -> None`

### `_save(self) -> None`

## Internal functions

### `_platform() -> str`

### `_probe_battery() -> Dict[str, Any]`

Best-effort battery read — nulls where the OS doesn't expose it.

### `_probe_foreground() -> str`

Foreground window title — Win32 only; empty string elsewhere.

### `_activity_kind(label: str, confidence: float) -> str`
