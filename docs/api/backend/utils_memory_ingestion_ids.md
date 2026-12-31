# `utils.memory_ingestion.ids`

<small>`utils/memory_ingestion/ids.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory_ingestion/ids.py)</small>

## class `StableIdFactory`

### `__init__(self, namespace: str)`

### `new_id(self, prefix: str, *parts: Any) -> str`

## Functions

### `canonical_json(value: Any) -> str`

### `stable_hash(*parts: Any, length: int = 32) -> str`

### `stable_hmac(key: str, value: str, length: int = 32) -> str`

### `edit_distance(a: str, b: str) -> int`

Levenshtein edit distance between two strings.
