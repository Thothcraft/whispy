# `models.notification_message`

<small>`models/notification_message.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/notification_message.py)</small>

**`MAX_CONTENT_BLOCKS_BYTES`** = `3000`


## class `NotificationMessage(BaseModel)`

- **`id`** = `str`
- **`created_at`** = `str`
- **`sender`** = `str`
- **`plugin_id`** = `Optional[str]`
- **`from_integration`** = `str`
- **`type`** = `str`
- **`notification_type`** = `str`
- **`text`** = `Optional[str]`
- **`navigate_to`** = `Optional[str]`
- **`content_blocks`** = `Optional[list[dict[str, Any]]]`

### `get_message_as_dict(message: 'NotificationMessage') -> dict[str, object]`

`@staticmethod`
