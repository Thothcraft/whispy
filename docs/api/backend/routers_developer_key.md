# `routers.developer_key`

<small>`routers/developer_key.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/developer_key.py)</small>

Introspection for the calling Developer API credential; no user content access.

## Functions

### `get_calling_api_key(auth: ApiKeyAuth = Depends(with_rate_limit_context(get_api_key_auth, 'dev:key_read')))`

`@router.get('/v1/dev/key', response_model=DevApiKey, tags=['API Keys'], summary='Get calling API key', operation_id='getCallingApiKey', description="Return only the calling key's metadata and effective scopes. No data scope is required.")`
