# `models.agent_refs`

<small>`models/agent_refs.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/agent_refs.py)</small>

Record authorization and exact transcript fragment selection for Dream citations.

## Functions

### `base_ref(ref: str) -> str`

### `canonical_collection(collection: str) -> str`

Legacy `memories` is the same owner collection as `memory_items`.

### `canonical_ref(ref: str) -> str`

New sessions use one memory ref spelling; stored legacy receipts still decode.

### `has_ref(ref: str, records) -> bool`

### `cited_value(ref: str, records)`

A fragment selects one segment by its ID or exact start time; never widen it.

## Internal functions

### `_seconds(value)`
