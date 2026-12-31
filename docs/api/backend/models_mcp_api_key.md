# `models.mcp_api_key`

<small>`models/mcp_api_key.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/mcp_api_key.py)</small>

## class `McpApiKey(BaseModel)`

- **`id`** = `str`
- **`name`** = `str`
- **`key_prefix`** = `str`
- **`created_at`** = `datetime`
- **`last_used_at`** = `Optional[datetime]`
- **`app_id`** = `Optional[str]`
- **`scopes`** = `Optional[list[str]]`

## class `McpApiKeyDB(McpApiKey)`

- **`user_id`** = `str`
- **`hashed_key`** = `str`

## class `McpApiKeyCreate(BaseModel)`

- **`name`** = `str`
- **`scopes`** = `Optional[list[str]]`

## class `McpApiKeyCreated(McpApiKey)`

- **`key`** = `str`
- **`connector_access`** = `ConnectorAccess`
