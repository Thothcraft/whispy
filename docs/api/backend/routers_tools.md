# `routers.tools`

<small>`routers/tools.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/tools.py)</small>

Platform tools router — exposes backend tools as REST endpoints for any client.

Unlike /v1/agent/execute-tool (which wraps LangChain tools for VM agents),
these endpoints are direct REST with proper HTTP semantics, designed for
desktop, web, and mobile agent clients.

Endpoints:
- GET   /v1/tools/conversations          — list conversations
- POST  /v1/tools/conversations/search   — semantic search conversations
- GET   /v1/tools/memories               — list memories/facts
- POST  /v1/tools/memories/search        — semantic search memories
- GET   /v1/tools/action-items           — list action items
- POST  /v1/tools/action-items           — create action item
- PATCH /v1/tools/action-items/{id}      — update action item
- POST  /v1/tools/calendar-events        — create calendar event

## class `ToolSource(BaseModel)`

- **`kind`** = `str`
- **`source_id`** = `str`
- **`title`** = `str`
- **`preview`** = `str`
- **`created_at`** = `Optional[str]`
- **`moment_timestamp_ms`** = `Optional[int]`
- **`app_name`** = `Optional[str]`
- **`url`** = `Optional[str]`

### `require_http_url(cls, value: Optional[str]) -> Optional[str]`

`@field_validator('url')` `@classmethod`

## class `ToolResponse(BaseModel)`

- **`tool_name`** = `str`
- **`result_text`** = `str`
- **`is_error`** = `bool`
- **`sources`** = `list[ToolSource]`

## class `SearchConversationsRequest(BaseModel)`

- **`query`** = `str`
- **`start_date`** = `Optional[str]`
- **`end_date`** = `Optional[str]`
- **`limit`** = `int`
- **`include_transcript`** = `bool`
- **`transcript_query`** = `Optional[str]`
- **`transcript_cursor`** = `Optional[str]`

## class `SearchMemoriesRequest(BaseModel)`

- **`query`** = `str`
- **`limit`** = `int`
- **`view`** = `Literal['useful_now', 'history', 'all']`
- **`as_of`** = `Optional[datetime]`

### `require_as_of_timezone(cls, value: Optional[datetime]) -> Optional[datetime]`

`@field_validator('as_of')` `@classmethod`

## class `CreateActionItemRequest(BaseModel)`

- **`description`** = `str`
- **`due_at`** = `Optional[str]`
- **`conversation_id`** = `Optional[str]`

## class `UpdateActionItemRequest(BaseModel)`

- **`completed`** = `Optional[bool]`
- **`description`** = `Optional[str]`
- **`due_at`** = `Optional[str]`

## class `CreateCalendarEventRequest(BaseModel)`

- **`title`** = `str`
- **`start_time`** = `datetime`
- **`end_time`** = `datetime`
- **`description`** = `Optional[str]`
- **`location`** = `Optional[str]`
- **`attendees`** = `Optional[str]`

### `require_timezone(cls, value: datetime) -> datetime`

`@field_validator('start_time', 'end_time')` `@classmethod`

## class `SearchChunksRequest(BaseModel)`

- **`query`** = `str`
- **`limit`** = `int`

## Functions

### `get_conversations(start_date: Optional[str] = Query(default=None, description='ISO date with timezone'), end_date: Optional[str] = Query(default=None, description='ISO date with timezone'), limit: int = Query(default=20, ge=1, le=5000), offset: int = Query(default=0, ge=0), include_transcript: bool = Query(default=True), uid: str = Depends(get_current_user_uid))`

`@router.get('/v1/tools/conversations', response_model=ToolResponse)`

### `search_conversations(body: SearchConversationsRequest, uid: str = Depends(with_rate_limit(get_current_user_uid, 'tools:search')))`

`@router.post('/v1/tools/conversations/search', response_model=ToolResponse)`

### `search_conversation_chunks(body: SearchChunksRequest, uid: str = Depends(with_rate_limit(get_current_user_uid, 'tools:search')))`

`@router.post('/v1/tools/conversations/search-chunks', response_model=ToolResponse)`

Semantic search over RAW transcript chunks (verbatim evidence with dates).

Complements /conversations/search, which matches against conversation summaries:
summaries drop specifics (exact dates, names, numbers), so detail questions need
this verbatim layer. Returns chunks newest-relevant with their conversation date,
plus typed sources (one per parent conversation, best chunk first) so clients can
cite verbatim evidence the same way they cite summary results.

### `get_memories(limit: int = Query(default=50, ge=1, le=5000), offset: int = Query(default=0, ge=0), start_date: Optional[str] = Query(default=None, description='ISO date with timezone'), end_date: Optional[str] = Query(default=None, description='ISO date with timezone'), view: Literal['useful_now', 'history', 'all'] = Query(default='useful_now', description='Temporal memory view; history is an explicit dated recall request'), as_of: Optional[datetime] = Query(default=None, description='Optional timezone-aware traversal anchor'), uid: str = Depends(get_current_user_uid))`

`@router.get('/v1/tools/memories', response_model=ToolResponse)`

### `search_memories(body: SearchMemoriesRequest, uid: str = Depends(with_rate_limit(get_current_user_uid, 'tools:search')))`

`@router.post('/v1/tools/memories/search', response_model=ToolResponse)`

### `get_action_items(limit: int = Query(default=50, ge=1, le=500), offset: int = Query(default=0, ge=0), completed: Optional[bool] = Query(default=None), conversation_id: Optional[str] = Query(default=None), start_date: Optional[str] = Query(default=None, description='ISO date with timezone'), end_date: Optional[str] = Query(default=None, description='ISO date with timezone'), due_start_date: Optional[str] = Query(default=None, description='ISO date with timezone'), due_end_date: Optional[str] = Query(default=None, description='ISO date with timezone'), uid: str = Depends(get_current_user_uid))`

`@router.get('/v1/tools/action-items', response_model=ToolResponse)`

### `create_action_item(body: CreateActionItemRequest, uid: str = Depends(with_rate_limit(get_current_user_uid, 'tools:mutate')))`

`@router.post('/v1/tools/action-items', response_model=ToolResponse)`

### `update_action_item(action_item_id: str, body: UpdateActionItemRequest, uid: str = Depends(with_rate_limit(get_current_user_uid, 'tools:mutate')))`

`@router.patch('/v1/tools/action-items/{action_item_id}', response_model=ToolResponse)`

### `async create_calendar_event(body: CreateCalendarEventRequest, uid: str = Depends(with_rate_limit(get_current_user_uid, 'tools:mutate')))`

`@router.post('/v1/tools/calendar-events', response_model=ToolResponse)`

## Internal functions

### `_ok(tool_name: str, text: str, sources: Optional[list[dict]] = None) -> dict`

### `_transcript_chunk_source(row: dict[str, Any]) -> dict[str, Any]`

Typed source for one hydrated chunk row, shaped exactly like the sibling
conversation sources (`_append_conversation_source`): kind 'conversation' with
the PARENT conversation id, so chunk citations share the summary results' ref
namespace and no client citation validation changes. The preview is the
verbatim excerpt flattened to one line — it is quoted into client prompts, so
it must not be able to forge line-oriented prompt structure.
