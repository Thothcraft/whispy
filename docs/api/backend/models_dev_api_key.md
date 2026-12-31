# `models.dev_api_key`

<small>`models/dev_api_key.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/dev_api_key.py)</small>

## class `DevApiKey(BaseModel)`

- **`id`** = `str`
- **`name`** = `str`
- **`key_prefix`** = `str`
- **`created_at`** = `datetime`
- **`last_used_at`** = `Optional[datetime]`
- **`scopes`** = `Optional[List[str]]`

## class `DevApiKeyDB(DevApiKey)`

- **`user_id`** = `str`
- **`hashed_key`** = `str`

## class `DevApiKeyCreate(BaseModel)`

- **`name`** = `str`
- **`scopes`** = `Optional[List[str]]`

## class `DevApiKeyCreated(DevApiKey)`

- **`key`** = `str`
