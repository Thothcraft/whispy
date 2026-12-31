# `whispy.whispy.cloud.context`

<small>`whispy/whispy/cloud/context.py` · [source](https://github.com/Thothcraft/whispy/blob/main/packages/whispy/whispy/cloud/context.py)</small>

Context cache — a client's local mirror of Brain's context model.

Polls ``/v1/context/snapshot`` and serves it locally so consumers read
context without hammering Brain. Predictions arrive as evidence; states
are derived server-side and cached here.

## class `ContextCache`

TTL-cached snapshot of the user's context model.

### `__init__(self, fetcher: Callable[[], Dict[str, Any]], ttl_s: float = 5.0)`

### `refresh(self) -> Dict[str, Any]`

### `snapshot(self, max_age_s: Optional[float] = None) -> Dict[str, Any]`

### `state(self, key: str, entity_id: str = '') -> Optional[Dict[str, Any]]`

### `entities(self, kind: str = '') -> List[Dict[str, Any]]`

### `last_error(self) -> Optional[str]`

`@property`
