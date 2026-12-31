# `utils.conversation_shape`

<small>`utils/conversation_shape.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversation_shape.py)</small>

Wall-clock / speech / segment shape of a conversation at first completed persist.

Fail-open: a metric or log error must never fail a conversation. Labels are a
closed vocabulary — never uid, conversation id, device id, or free text.

**`SHAPE_SOURCES`** = `frozenset(CONVERSATION_SHAPE_SOURCES)`

**`_INTEGRATION_SOURCES`** = `frozenset({'workflow', 'external_integration'})`

**`_DURATION_LE`** = `tuple((str(edge) for edge in CONVERSATION_DURATION_BUCKETS)) + ('+Inf',)`

**`_SEGMENT_LE`** = `tuple((str(edge) for edge in CONVERSATION_SEGMENT_BUCKETS)) + ('+Inf',)`


## Functions

### `classify_conversation_source(payload: object) -> str`

Closed shape source. Bound: 6 values in SHAPE_SOURCES.

### `wall_clock_seconds(payload: object) -> float | None`

### `observe_completed_conversation_shape(uid: str, payload: object) -> None`

Record shape + product events for one first completed persist. Never raises.

## Internal functions

### `_source_token(raw: object) -> str`

### `_as_datetime(raw: object) -> datetime | None`

Parse a stored timestamp, reading a naive value as UTC.

Payloads can mix naive and aware timestamps. Subtracting one from the other
raises TypeError, which drops the whole shape observation.
