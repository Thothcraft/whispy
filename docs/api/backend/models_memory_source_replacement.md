# `models.memory_source_replacement`

<small>`models/memory_source_replacement.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/memory_source_replacement.py)</small>

Committed receipt for one idempotent conversation-source replacement.

## class `ConversationSourceReplacementReceipt(BaseModel)`

- **`replacement_id`** = `str`
- **`replacement_digest`** = `str`
- **`uid`** = `str`
- **`conversation_id`** = `str`
- **`operation_id`** = `str`
- **`control_state`** = `MemoryControlState`
- **`retracted_memory_ids`** = `List[str]`
- **`committed_memory_ids`** = `List[str]`
- **`reactivated_memory_ids`** = `List[str]`
- **`tombstoned_evidence_ids`** = `List[str]`
- **`committed_at`** = `datetime`

### `validate_nonblank(cls, value: str) -> str`

`@field_validator('replacement_id', 'replacement_digest', 'uid', 'conversation_id', 'operation_id')` `@classmethod`

### `validate_timezone(cls, value: datetime) -> datetime`

`@field_validator('committed_at')` `@classmethod`
