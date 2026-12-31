# `models.conversation_photo`

<small>`models/conversation_photo.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/conversation_photo.py)</small>

## class `ConversationPhoto(BaseModel)`

- **`id`** = `Optional[str]`
- **`base64`** = `str`
- **`storage_id`** = `Optional[str]`
- **`content_type`** = `Optional[str]`
- **`description`** = `Optional[str]`
- **`created_at`** = `datetime`
- **`discarded`** = `bool`
- **`data_protection_level`** = `Optional[str]`

### `validate_storage_id(cls, value: Optional[str]) -> Optional[str]`

`@field_validator('storage_id')` `@classmethod`

### `validate_content_type(cls, value: Optional[str]) -> Optional[str]`

`@field_validator('content_type')` `@classmethod`

### `photos_as_string(photos: List['ConversationPhoto'], include_timestamps: bool = False, *, started_at: Optional[datetime] = None, clock: Optional[DisplayClock] = None) -> str`

`@staticmethod`
