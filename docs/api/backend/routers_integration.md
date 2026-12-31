# `routers.integration`

<small>`routers/integration.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/integration.py)</small>

**`MAX_STATUSES_FILTER_VALUES`** = `20`


## Functions

### `async create_conversation_via_integration(request: Request, app_id: str, create_conversation: conversation_models.ExternalIntegrationCreateConversation, uid: str, authorization: Optional[str] = Header(None)) -> integration_models.ConversationCreateResponse`

`@router.post('/v2/integrations/{app_id}/user/conversations', response_model=integration_models.ConversationCreateResponse, tags=['integration', 'conversations'])`

### `create_memories_via_integration(request: Request, app_id: str, fact_data: integration_models.ExternalIntegrationCreateMemory, uid: str, authorization: Optional[str] = Header(None)) -> Dict[str, Any]`

`@router.post('/v2/integrations/{app_id}/user/memories', response_model=EmptyResponse, tags=['integration', 'memories'])`

### `get_memories_via_integration(request: Request, app_id: str, uid: str, limit: int = Query(100, ge=1, le=1000), offset: int = Query(0, ge=0), authorization: Optional[str] = Header(None)) -> Dict[str, Any]`

`@router.get('/v2/integrations/{app_id}/memories', response_model=integration_models.MemoriesResponse, response_model_exclude_none=True, tags=['integration', 'memories'])`

Get all memories (facts) for a user via integration API.
Authentication is required via API key in the Authorization header.

### `get_conversations_via_integration(request: Request, app_id: str, uid: str, limit: int = Query(100, ge=1, le=1000), offset: int = Query(0, ge=0), include_discarded: bool = Query(False), statuses: List[str] = Query([]), start_date: Optional[Union[datetime, str]] = Query(None, description='Filter conversations after this date (ISO format)'), end_date: Optional[Union[datetime, str]] = Query(None, description='Filter conversations before this date (ISO format)'), max_transcript_segments: int = Query(100, ge=-1, le=1000, description='Maximum number of transcript segments to include per conversation. Use -1 for no limit.'), authorization: Optional[str] = Header(None)) -> Dict[str, Any]`

`@router.get('/v2/integrations/{app_id}/conversations', response_model=integration_models.ConversationsResponse, response_model_exclude_none=True, tags=['integration', 'conversations'])`

Get all conversations for a user via integration API.
Authentication is required via API key in the Authorization header.

Optional date range filtering:
- start_date: Filter conversations after this date (ISO format)
- end_date: Filter conversations before this date (ISO format)

### `search_conversations_via_integration(request: Request, app_id: str, uid: str, search_request: SearchRequest, max_transcript_segments: int = Query(100, ge=-1, le=1000, description='Maximum number of transcript segments to include per conversation. Use -1 for no limit.'), authorization: Optional[str] = Header(None)) -> Dict[str, Any]`

`@router.post('/v2/integrations/{app_id}/search/conversations', response_model=integration_models.SearchConversationsResponse, response_model_exclude_none=True, tags=['integration', 'conversations'])`

Search conversations for a user via integration API.
Authentication is required via API key in the Authorization header.

### `send_notification_via_integration(request: Request, app_id: str, message: str, uid: str, authorization: Optional[str] = Header(None)) -> JSONResponse`

`@router.post('/v2/integrations/{app_id}/notification', response_model=integration_models.IntegrationNotificationResponse, tags=['integration', 'notifications'])`

### `get_tasks_via_integration(request: Request, app_id: str, uid: str, limit: int = Query(100, ge=1, le=1000), offset: int = Query(0, ge=0), completed: Optional[bool] = Query(None, description='Filter by completion status'), conversation_id: Optional[str] = Query(None, description='Filter by conversation ID'), start_date: Optional[Union[datetime, str]] = Query(None, description='Filter by creation start date (ISO format or YYYY-MM-DD)'), end_date: Optional[Union[datetime, str]] = Query(None, description='Filter by creation end date (ISO format or YYYY-MM-DD)'), due_start_date: Optional[Union[datetime, str]] = Query(None, description='Filter by due start date (ISO format or YYYY-MM-DD)'), due_end_date: Optional[Union[datetime, str]] = Query(None, description='Filter by due end date (ISO format or YYYY-MM-DD)'), authorization: Optional[str] = Header(None)) -> Dict[str, Any]`

`@router.get('/v2/integrations/{app_id}/tasks', response_model=integration_models.TasksResponse, response_model_exclude_none=True, tags=['integration', 'tasks'])`

Get all tasks (action items) for a user via integration API.
Authentication is required via API key in the Authorization header.

Optional filters:
- **completed**: Filter by completion status (true/false/null for all)
- **conversation_id**: Filter by conversation ID
- **start_date**: Filter by creation start date (ISO format or YYYY-MM-DD)
- **end_date**: Filter by creation end date (ISO format or YYYY-MM-DD)
- **due_start_date**:  Filter by due start date (ISO format or YYYY-MM-DD)
- **due_end_date**: Filter by due end date (ISO format or YYYY-MM-DD)

## Internal functions

### `async _resolve_geolocation(geolocation: Optional[Geolocation]) -> Optional[Geolocation]`

Enrich a raw geolocation with Google Places, keeping the original coordinates when the lookup
misses (returns None) so a geocode miss does not drop the location. Only enriches a geolocation that
has coordinates but no google_place_id yet.
