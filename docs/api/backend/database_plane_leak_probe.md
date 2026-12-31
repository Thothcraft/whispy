# `database.plane_leak_probe`

<small>`database/plane_leak_probe.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/plane_leak_probe.py)</small>

Content-free signal for routed-domain Firestore access by cell owners.

**`PLANE_LEAK`** = `Counter('plane_leak_total', 'Routed-domain Firestore reads and committed writes for cell owners.', ['op', 'collection', `

**`ROUTED_COLLECTIONS`** = `frozenset({'conversations', 'memories', 'memory_control', 'action_items', 'goals', 'workstreams', 'messages', 'chat_mess`


## Functions

### `record_plane_leak(path_parts: Any, op: Literal['read', 'write'], amount: float = 1) -> None`

Observe an access without changing its outcome. No work while routing is off.
