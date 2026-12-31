# `thoth.room`

<small>`thoth/room.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/room.py)</small>

Room layout — the synced source of truth (CONTRACT §1.2).

``GET /api/v1/room`` returns the ``room/v1`` document; ``PUT`` replaces it
(version-stamped via ``updated_at``) and notifies the daemon through
``on_change`` so the new layout is pushed to Brain and broadcast to
subscribers.

The node stays authoritative: portal edits arrive as relayed PUTs and are
persisted to ``~/.thoth/room.json`` here, never stored only remotely.

## class `RoomManager`

Persists and versions the node's room document.

### `__init__(self, path: Optional[Path] = None, on_change: Optional[Callable[[Dict[str, Any]], None]] = None)`

### `document(self) -> Dict[str, Any]`

### `put(self, doc: Dict[str, Any]) -> Dict[str, Any]`

Replace the room document — bumps ``updated_at`` and emits
``room_changed`` through the on_change callback.

**Internal methods**

### `_load(self) -> Dict[str, Any]`

### `_save(self) -> None`

## Functions

### `normalize_room(doc: Dict[str, Any]) -> Dict[str, Any]`

Coerce an incoming room body into a well-formed ``room/v1`` doc.

Unknown keys are dropped; missing sections take defaults. Numeric
fields are cast defensively so a sloppy editor can't wedge the
renderer with strings.

## Internal functions

### `_num(value: Any, default: float = 0.0) -> float`

### `_vec3(value: Any, default = (0.0, 0.0, 0.0)) -> list`
