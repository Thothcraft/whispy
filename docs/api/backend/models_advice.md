# `models.advice`

<small>`models/advice.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/advice.py)</small>

Advice — proactive coaching items.

Response wire shapes for /v1/advice*. Source of truth for the advice response
schema; routers/database construct dicts matching these fields.

Collection: users/{uid}/advice.

## class `Advice(BaseModel)`

A single advice item shown to the user.

- **`id`** = `str`
- **`content`** = `str`
- **`category`** = `str`
- **`reasoning`** = `Optional[str]`
- **`source_app`** = `Optional[str]`
- **`confidence`** = `float`
- **`context_summary`** = `Optional[str]`
- **`current_activity`** = `Optional[str]`
- **`created_at`** = `datetime`
- **`updated_at`** = `datetime`
- **`is_read`** = `bool`
- **`is_dismissed`** = `bool`
