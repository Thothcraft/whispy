# `models.conversation_tasks`

<small>`models/conversation_tasks.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/conversation_tasks.py)</small>

Read-only task membership; task contents never enter this representation.

## class `ConversationTaskPresenceRequest(BaseModel)`

- **`conversation_ids`** = `List[str]`

### `valid_ids(cls, values: List[str]) -> List[str]`

`@field_validator('conversation_ids')` `@classmethod`

## class `ConversationTaskPresenceResponse(BaseModel)`

- **`presence`** = `Dict[str, bool]`

## class `TaskConversationPageRequest(BaseModel)`

- **`query`** = `str`
- **`folder_id`** = `Optional[str]`
- **`starred`** = `Optional[bool]`
- **`start_date`** = `Optional[datetime]`
- **`end_date`** = `Optional[datetime]`
- **`include_discarded`** = `bool`
- **`limit`** = `int`
- **`cursor`** = `Optional[str]`

### `ordered_dates(self)`

`@model_validator(mode='after')`

## class `TaskConversationPageResponse(BaseModel)`

- **`items`** = `List[Conversation]`
- **`next_cursor`** = `Optional[str]`
- **`partial`** = `bool`
