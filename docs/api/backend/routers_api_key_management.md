# `routers.api_key_management`

<small>`routers/api_key_management.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/api_key_management.py)</small>

Dependency-light HTTP boundary for MCP and Developer API-key lifecycle.

## Functions

### `get_mcp_keys(uid: str = Depends(get_current_user_id))`

`@mcp_router.get('/v1/mcp/keys', response_model=List[McpApiKey], tags=['mcp'], summary='Get Keys', operation_id='get_keys_v1_mcp_keys_get')`

### `get_mcp_key_scope_contract(uid: str = Depends(get_current_user_id))`

`@mcp_router.get('/v1/mcp/keys/scopes', response_model=ConnectorAccess, tags=['mcp'], summary='Get Key Scope Contract', operation_id='get_mcp_key_scope_contract')`

### `create_mcp_key(key_data: McpApiKeyCreate, uid: str = Depends(get_current_user_id))`

`@mcp_router.post('/v1/mcp/keys', response_model=McpApiKeyCreated, tags=['mcp'], summary='Create Key', operation_id='create_key_v1_mcp_keys_post')`

### `delete_mcp_key(key_id: str, uid: str = Depends(get_current_user_id))`

`@mcp_router.delete('/v1/mcp/keys/{key_id}', status_code=204, tags=['mcp'], summary='Delete Key', operation_id='delete_key_v1_mcp_keys__key_id__delete')`

### `get_developer_keys(uid: str = Depends(get_current_user_id))`

`@developer_router.get('/v1/dev/keys', response_model=List[DevApiKey], tags=['API Keys'], summary='Get Keys', operation_id='listApiKeys')`

### `create_developer_key(key_data: DevApiKeyCreate, uid: str = Depends(get_current_user_id))`

`@developer_router.post('/v1/dev/keys', response_model=DevApiKeyCreated, tags=['API Keys'], summary='Create Key', operation_id='createApiKey')`

Create a new Developer API key with optional scopes.

- **name**: Descriptive name for the key
- **scopes**: Optional list of scopes. If not provided, defaults to read-only access.
  Available scopes:
  - conversations:read
  - conversations:write
  - memories:read
  - memories:write
  - action_items:read
  - action_items:write
  - goals:read
  - goals:write
  - people:read (explicit opt-in)
  - profile:read (explicit opt-in)
  - screen_activity:read (explicit opt-in)

### `delete_developer_key(key_id: str, uid: str = Depends(get_current_user_id))`

`@developer_router.delete('/v1/dev/keys/{key_id}', status_code=204, tags=['API Keys'], summary='Delete Key', operation_id='revokeApiKey')`
