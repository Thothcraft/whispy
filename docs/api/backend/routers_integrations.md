# `routers.integrations`

<small>`routers/integrations.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/integrations.py)</small>

**`OAUTH_STATE_EXPIRY`** = `600`

**`DERIVED_INTEGRATIONS`** = `{'gmail': (GOOGLE_INTEGRATION_KEY, GMAIL_READONLY_SCOPE)}`


## class `IntegrationData(BaseModel)`

Compatibility input for integrations without a server OAuth flow.

Deprecated credential fields remain in the released app-client schema, but
registered OAuth providers are rejected before any value is persisted.

- **`connected`** = `bool`
- **`access_token`** = `Optional[str]`
- **`refresh_token`** = `Optional[str]`

## class `AppleHealthSyncData(BaseModel)`

Health data synced from Apple Health on iOS device

- **`period_days`** = `int`
- **`total_steps`** = `Optional[int]`
- **`average_steps_per_day`** = `Optional[float]`
- **`daily_steps`** = `Optional[List[Dict[str, Any]]]`
- **`total_sleep_hours`** = `Optional[float]`
- **`total_in_bed_hours`** = `Optional[float]`
- **`sleep_sessions_count`** = `Optional[int]`
- **`sleep_sessions`** = `Optional[List[Dict[str, Any]]]`
- **`daily_sleep`** = `Optional[List[Dict[str, Any]]]`
- **`heart_rate_average`** = `Optional[float]`
- **`heart_rate_min`** = `Optional[float]`
- **`heart_rate_max`** = `Optional[float]`
- **`total_active_energy`** = `Optional[float]`
- **`average_active_energy_per_day`** = `Optional[float]`
- **`daily_active_energy`** = `Optional[List[Dict[str, Any]]]`
- **`workouts`** = `Optional[List[Dict[str, Any]]]`

## class `IntegrationResponse(BaseModel)`

Response containing integration status

- **`connected`** = `bool`
- **`app_key`** = `str`
- **`read_selection_configured`** = `Optional[bool]`

## class `IntegrationMutationResponse(BaseModel)`

- **`status`** = `str`
- **`app_key`** = `str`

## class `AppleHealthSyncResponse(BaseModel)`

- **`status`** = `str`
- **`app_key`** = `str`
- **`synced_at`** = `str`
- **`data_types_synced`** = `list[str]`

## class `ConnectorSynthesisRequest(BaseModel)`

- **`model_config`** = `{'extra': 'forbid'}`
- **`source`** = `Literal['calendar', 'gmail', 'notes']`
- **`items`** = `List[str]`
- **`existing_memories`** = `List[str]`

## class `ConnectorSynthesisTask(BaseModel)`

- **`model_config`** = `{'extra': 'forbid'}`
- **`description`** = `str`
- **`priority`** = `str`
- **`due_at`** = `str`

## class `ConnectorSynthesisResponse(BaseModel)`

- **`model_config`** = `{'extra': 'forbid'}`
- **`memories`** = `List[str]`
- **`tasks`** = `List[ConnectorSynthesisTask]`
- **`profile`** = `str`

## class `OAuthUrlResponse(BaseModel)`

Response containing OAuth authorization URL

- **`auth_url`** = `str`

## class `OAuthProviderConfig(BaseModel)`

Configuration for OAuth provider-specific logic

- **`token_endpoint`** = `str`
- **`token_request_type`** = `str`
- **`token_request_data`** = `Dict[str, Any]`
- **`additional_headers`** = `Dict[str, str]`

### `async fetch_additional_data(self, client: httpx.AsyncClient, access_token: str) -> Dict[str, Any]`

Hook for fetching provider-specific data after token exchange

## Functions

### `get_http_client() -> httpx.AsyncClient`

Get or create the HTTP client instance.

### `async close_http_client()`

Close the HTTP client and cleanup resources.

### `render_oauth_response(request: Request, app_key: str, success: bool = True, redirect_url: Optional[str] = None, error_type: Optional[str] = None) -> HTMLResponse`

Render OAuth callback response using template.

Args:
    request: FastAPI request object
    app_key: Integration app key (google_calendar, whoop)
    success: Whether the OAuth flow was successful
    redirect_url: Deep link URL to redirect to (for success case)
    error_type: Type of error (missing_code, invalid_state, config_error, server_error)

### `validate_and_consume_oauth_state(state_token: Optional[str]) -> Optional[Dict[str, str]]`

Validate OAuth state token and return associated data.
Deletes the state token after validation to prevent replay attacks.

Returns:
    Dict with 'uid' and 'app_key' if valid, None if invalid/expired

### `async synthesize_connector_data(body: ConnectorSynthesisRequest, uid: str = Depends(cast(Callable[..., str], _auth_module.with_rate_limit(auth.get_current_user_uid, 'connectors:synthesize'))))`

`@router.post('/v1/connectors/synthesize', tags=['integrations'], response_model=ConnectorSynthesisResponse)`

Return-only calendar/gmail/notes synthesis through the managed memories feature.

Does not write Firestore. Desktop connector importers call this instead of building
their own prompts and inventing memories via Anthropic Haiku chat completions, then
persist through the normal memory/task write APIs.

### `get_integration(app_key: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/integrations/{app_key}', response_model=IntegrationResponse, response_model_exclude_none=True, tags=['integrations'])`

Get integration connection status for the current user.

Gmail has no grant of its own — it rides the Google Calendar OAuth grant and is
connected only when that grant actually carries the Gmail scope.

### `save_integration(app_key: str, data: IntegrationData, uid: str = Depends(auth.get_current_user_uid))`

`@router.put('/v1/integrations/{app_key}', tags=['integrations'], response_model=IntegrationMutationResponse)`

Save non-secret state for integrations without server-managed OAuth.

OAuth credentials are accepted only from a provider callback into the
encrypted control plane. This legacy compatibility route cannot inject or
replace a provider token.

### `delete_integration(app_key: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/integrations/{app_key}', status_code=204, tags=['integrations'])`

Delete an integration connection.

Deleting a derived integration deletes the grant it rides on — there is no
separate token to revoke.

### `sync_apple_health_data(data: AppleHealthSyncData, uid: str = Depends(auth.get_current_user_uid))`

`@router.put('/v1/integrations/apple-health/sync', response_model=AppleHealthSyncResponse, tags=['integrations'])`

Sync Apple Health data from the iOS device.

This endpoint receives health data collected from Apple HealthKit on the user's
iPhone/Apple Watch and stores it for use in chat queries.

Unlike other integrations that use OAuth, Apple Health data is pushed from the device.

### `get_oauth_url(app_key: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/integrations/{app_key}/oauth-url', response_model=OAuthUrlResponse, tags=['integrations'])`

Get OAuth authorization URL for an integration.
Frontend opens this URL in browser to start OAuth flow.
Uses secure random state tokens to prevent CSRF attacks.

A derived integration (Gmail) authorizes through the grant it rides on, so the
whole flow — state, provider config and callback — runs under the source key.

### `async handle_oauth_callback(request: Request, app_key: str, code: Optional[str], state: Optional[str], provider_config: OAuthProviderConfig) -> HTMLResponse`

Generic OAuth callback handler that works for all providers.

Args:
    request: FastAPI request object
    app_key: Integration app key (google_calendar, whoop)
    code: Authorization code from OAuth provider
    state: State token for CSRF protection
    provider_config: Provider-specific configuration

Returns:
    HTMLResponse with OAuth callback page

### `async oauth_callback(request: Request, app_key: str, code: Optional[str] = Query(None), state: Optional[str] = Query(None))`

`@router.get('/v2/integrations/{app_key}/callback', response_class=HTMLResponse, tags=['integrations', 'oauth'])`

### `async shutdown_http_client()`

`@router.on_event('shutdown')`

Cleanup HTTP client on app shutdown.
