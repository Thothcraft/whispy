# `utils.agent_capabilities.search`

<small>`utils/agent_capabilities/search.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/agent_capabilities/search.py)</small>

Owner-scoped bounded agent search over existing search and history authorities.

**`_HISTORY_SCAN_CAP`** = `160`


## class `OwnerSearch`

### `__init__(self, uid, *, required_candidates = None)`

### `async read(self, ref)`

### `async hydrate(self, ref, request)`

### `async search(self, request, *, byte_budget = 64000)`

**Internal methods**

### `async _projected(self, ref, request)`

## Functions

### `snippet(row, *, limit = 240)`

### `matches(row, request)`

### `project_search_row(row, *, person_id = None)`

Fields the snippet and filters use. The rest of a capture is not retained.

A speaker filter records the requested person wherever they appear. Other
speaker ids are not retained once the snippet window is full.

## Internal functions

### `_clip(value, limit)`
