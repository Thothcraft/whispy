# `utils.conversation_shape_fields`

<small>`utils/conversation_shape_fields.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversation_shape_fields.py)</small>

Pure conversation shape calculations shared by metrics and size diagnostics.

## Functions

### `payload_field(payload: object, name: str) -> object`

### `speech_seconds(payload: object) -> float`

### `segment_count(payload: object) -> int`

### `bucket_le(value: float, edges: tuple[int, ...]) -> str`

## Internal functions

### `_segment_span(segment: object) -> float`
