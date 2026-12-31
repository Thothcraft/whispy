# `thoth.entities`

<small>`thoth/entities.py` · [source](https://github.com/Thothcraft/thothcraft-iot/blob/main/firmware/room-node/thoth/entities.py)</small>

Entity + relationship store — persons, devices, spaces and the
edges between them ("wears", "owns", "located_in").

Backed by ``~/.thoth/entities.json``. Ids are namespaced keys
(``person:<uuid>``, ``device:<uuid>``, ``space:<slug>``) — the same
keyspace observation ``subject``/``entity_id`` use, so evidence and
identity join without translation.

## class `EntityStore`

### `__init__(self, path: Path)`

### `upsert(self, entity_id: Optional[str] = None, type: str = 'device', name: Optional[str] = None, attributes: Optional[Dict[str, Any]] = None) -> Dict[str, Any]`

Create or update an entity; returns the record.

### `remove(self, entity_id: str) -> bool`

### `get(self, entity_id: str) -> Optional[Dict[str, Any]]`

### `list(self, type: Optional[str] = None) -> List[Dict[str, Any]]`

### `relate(self, from_id: str, to_id: str, rel: str) -> Dict[str, Any]`

from_id --rel--> to_id (e.g. person:x wears device:y).

### `unrelate(self, from_id: str, to_id: str, rel: str) -> bool`

### `relations(self, entity_id: Optional[str] = None, rel: Optional[str] = None) -> List[Dict[str, Any]]`

### `document(self) -> Dict[str, Any]`

**Internal methods**

### `_load(self) -> Dict[str, Any]`

### `_save(self) -> None`
