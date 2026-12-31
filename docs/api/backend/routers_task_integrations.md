# `routers.task_integrations`

<small>`routers/task_integrations.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/task_integrations.py)</small>

**`OAUTH_STATE_EXPIRY`** = `600`

**`CLEARABLE_SELECTION_FIELDS`** = `('workspace_gid', 'workspace_name', 'project_gid', 'project_name', 'default_list_id', 'default_list_title', 'team_id', '`


## class `TaskIntegrationData(BaseModel)`

Data for a task integration connection

- **`connected`** = `bool`
- **`access_token`** = `Optional[str]`
- **`refresh_token`** = `Optional[str]`
- **`user_gid`** = `Optional[str]`
- **`workspace_gid`** = `Optional[str]`
- **`workspace_name`** = `Optional[str]`
- **`project_gid`** = `Optional[str]`
- **`project_name`** = `Optional[str]`
- **`default_list_id`** = `Optional[str]`
- **`default_list_title`** = `Optional[str]`
- **`user_id`** = `Optional[str]`
- **`team_id`** = `Optional[str]`
- **`team_name`** = `Optional[str]`
- **`space_id`** = `Optional[str]`
- **`space_name`** = `Optional[str]`
- **`list_id`** = `Optional[str]`
- **`list_name`** = `Optional[str]`

## class `TaskIntegrationStatus(BaseModel)`

Non-secret projection safe for clients, support tooling, and OpenAPI.

- **`model_config`** = `{'extra': 'forbid'}`
- **`app_key`** = `str`
- **`connected`** = `bool`

## class `TaskIntegrationsResponse(BaseModel)`

Response containing all task integrations

- **`integrations`** = `Dict[str, TaskIntegrationStatus]`
- **`default_app`** = `Optional[str]`

## class `DefaultTaskIntegrationRequest(BaseModel)`

Request to set default task integration

- **`app_key`** = `str`

## class `DefaultTaskIntegrationResponse(BaseModel)`

Response for default task integration

- **`default_app`** = `Optional[str]`

## class `TaskIntegrationMutationResponse(BaseModel)`

- **`status`** = `str`
- **`app_key`** = `str`

## class `AsanaWorkspacesResponse(BaseModel)`

- **`workspaces`** = `List[Dict[str, Any]]`

## class `AsanaProjectsResponse(BaseModel)`

- **`projects`** = `List[Dict[str, Any]]`

## class `ClickUpTeamsResponse(BaseModel)`

- **`teams`** = `List[Dict[str, Any]]`

## class `ClickUpSpacesResponse(BaseModel)`

- **`spaces`** = `List[Dict[str, Any]]`

## class `ClickUpListsResponse(BaseModel)`

- **`lists`** = `List[Dict[str, Any]]`

## class `OAuthUrlResponse(BaseModel)`

Response containing OAuth authorization URL

- **`auth_url`** = `str`

## class `CreateTaskRequest(BaseModel)`

Request to create a task in an integration

- **`title`** = `str`
- **`description`** = `Optional[str]`
- **`due_date`** = `Optional[str]`

## class `CreateTaskResponse(BaseModel)`

Response for task creation

- **`success`** = `bool`
- **`external_task_id`** = `Optional[str]`
- **`error`** = `Optional[str]`

## class `OAuthProviderConfig(BaseModel)`

Configuration for OAuth provider-specific logic

- **`token_endpoint`** = `str`
- **`token_request_type`** = `str`
- **`token_request_data`** = `Dict[str, Any]`
- **`additional_headers`** = `Dict[str, str]`

### `async fetch_additional_data(self, client: httpx.AsyncClient, access_token: str) -> Dict[str, Any]`

Hook for fetching provider-specific data after token exchange

## Functions

### `render_oauth_response(request: Request, app_key: str, success: bool = True, redirect_url: Optional[str] = None, error_type: Optional[str] = None) -> HTMLResponse`

Render OAuth callback response using template.

Args:
    request: FastAPI request object
    app_key: Integration app key (todoist, asana, etc.)
    success: Whether the OAuth flow was successful
    redirect_url: Deep link URL to redirect to (for success case)
    error_type: Type of error (missing_code, invalid_state, config_error, server_error)

### `validate_and_consume_oauth_state(state_token: Optional[str]) -> Optional[Dict[str, str]]`

Validate OAuth state token and return associated data.
Deletes the state token after validation to prevent replay attacks.

Returns:
    Dict with 'uid' and 'app_key' if valid, None if invalid/expired

### `get_task_integrations(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/task-integrations', response_model=TaskIntegrationsResponse, tags=['task-integrations'])`

Get all task integration connections for the current user.

### `get_default_task_integration(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/task-integrations/default', response_model=DefaultTaskIntegrationResponse, tags=['task-integrations'])`

Get the user's default task integration app.

### `set_default_task_integration(request: DefaultTaskIntegrationRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.put('/v1/task-integrations/default', response_model=DefaultTaskIntegrationResponse, tags=['task-integrations'])`

Set the user's default task integration app.

### `save_task_integration(app_key: str, data: TaskIntegrationData, uid: str = Depends(auth.get_current_user_uid))`

`@router.put('/v1/task-integrations/{app_key}', tags=['task-integrations'], response_model=TaskIntegrationMutationResponse)`

Save or update a task integration connection.

### `delete_task_integration(app_key: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/task-integrations/{app_key}', status_code=204, tags=['task-integrations'])`

Delete a task integration connection.

### `get_oauth_url(app_key: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/task-integrations/{app_key}/oauth-url', response_model=OAuthUrlResponse, tags=['task-integrations'])`

Get OAuth authorization URL for a task integration.
Frontend opens this URL in browser to start OAuth flow.
Uses secure random state tokens to prevent CSRF attacks.

### `async create_task_via_integration(app_key: str, request: CreateTaskRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/task-integrations/{app_key}/tasks', response_model=CreateTaskResponse, tags=['task-integrations'])`

Create a task in the specified integration using stored credentials.

### `async get_asana_workspaces(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/task-integrations/asana/workspaces', response_model=AsanaWorkspacesResponse, tags=['task-integrations'])`

Get user's Asana workspaces

### `async get_asana_projects(workspace_gid: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/task-integrations/asana/projects/{workspace_gid}', response_model=AsanaProjectsResponse, tags=['task-integrations'])`

Get projects in an Asana workspace

### `async get_clickup_teams(uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/task-integrations/clickup/teams', response_model=ClickUpTeamsResponse, tags=['task-integrations'])`

Get user's ClickUp teams

### `async get_clickup_spaces(team_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/task-integrations/clickup/spaces/{team_id}', response_model=ClickUpSpacesResponse, tags=['task-integrations'])`

Get spaces in a ClickUp team

### `async get_clickup_lists(space_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/task-integrations/clickup/lists/{space_id}', response_model=ClickUpListsResponse, tags=['task-integrations'])`

Get lists in a ClickUp space

### `async handle_oauth_callback(request: Request, app_key: str, code: Optional[str], state: Optional[str], provider_config: OAuthProviderConfig) -> HTMLResponse`

Generic OAuth callback handler that works for all providers.

Args:
    request: FastAPI request object
    app_key: Integration app key (todoist, asana, google_tasks, clickup)
    code: Authorization code from OAuth provider
    state: State token for CSRF protection
    provider_config: Provider-specific configuration

Returns:
    HTMLResponse with OAuth callback page

### `async todoist_oauth_callback(request: Request, code: Optional[str] = Query(None), state: Optional[str] = Query(None))`

`@router.get('/v2/integrations/todoist/callback', response_class=HTMLResponse, tags=['task-integrations', 'oauth'])`

OAuth callback endpoint for Todoist integration.

### `async asana_oauth_callback(request: Request, code: Optional[str] = Query(None), state: Optional[str] = Query(None))`

`@router.get('/v2/integrations/asana/callback', response_class=HTMLResponse, tags=['task-integrations', 'oauth'])`

OAuth callback endpoint for Asana integration.

### `async google_tasks_oauth_callback(request: Request, code: Optional[str] = Query(None), state: Optional[str] = Query(None))`

`@router.get('/v2/integrations/google-tasks/callback', response_class=HTMLResponse, tags=['task-integrations', 'oauth'])`

OAuth callback endpoint for Google Tasks integration.

### `async clickup_oauth_callback(request: Request, code: Optional[str] = Query(None), state: Optional[str] = Query(None))`

`@router.get('/v2/integrations/clickup/callback', response_class=HTMLResponse, tags=['task-integrations', 'oauth'])`

OAuth callback endpoint for ClickUp integration.

### `async shutdown_http_client()`

`@router.on_event('shutdown')`

Cleanup HTTP client on app shutdown.
