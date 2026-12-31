# `routers.developer_read`

<small>`routers/developer_read.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/developer_read.py)</small>

Developer read endpoints backed by the same handlers as hosted MCP.

## class `ConversationSearchResponse(BaseModel)`

- **`conversations`** = `List[Dict[str, Any]]`
- **`search_coverage`** = `str`
- **`message`** = `Optional[str]`

## class `MemorySearchResponse(BaseModel)`

- **`memories`** = `List[Dict[str, Any]]`
- **`effective_limit`** = `int`
- **`search_coverage`** = `str`
- **`message`** = `Optional[str]`

## class `PeopleResponse(BaseModel)`

- **`people`** = `List[Dict[str, Any]]`

## class `ProfileResponse(BaseModel)`

- **`profile`** = `Optional[Dict[str, Any]]`
- **`profile_text`** = `Optional[str]`
- **`generated_at`** = `Optional[Any]`
- **`data_sources_used`** = `Optional[Any]`
- **`message`** = `Optional[str]`

## class `ScreenActivityResponse(BaseModel)`

- **`screen_activity`** = `List[Dict[str, Any]]`
- **`next_cursor`** = `Optional[str]`
- **`has_more`** = `bool`

## Functions

### `external_read_scope(scope: str)`

### `search_conversations(request: Request, query: str = Query(..., min_length=1, max_length=2000), limit: int = Query(10, ge=1, le=100), start_date: Optional[datetime] = None, end_date: Optional[datetime] = None, auth: ApiKeyAuth = Depends(get_auth_with_conversations_read))`

`@router.get('/v1/dev/user/conversations/search', tags=['Conversations'], operation_id='searchConversations', response_model=ConversationSearchResponse)`

### `search_memories(request: Request, query: str = Query(..., min_length=1, max_length=2000), limit: int = Query(10, ge=1, le=20), auth_context: ProductAuthorizationContext = Depends(get_developer_memory_default_memory_read_context))`

`@router.get('/v1/dev/user/memories/search', tags=['Memories'], operation_id='searchMemories', response_model=MemorySearchResponse)`

### `get_people(request: Request, auth: ApiKeyAuth = Depends(external_read_scope('people:read')))`

`@router.get('/v1/dev/user/people', tags=['People'], operation_id='listPeople', response_model=PeopleResponse)`

### `get_profile(request: Request, auth: ApiKeyAuth = Depends(external_read_scope('profile:read')))`

`@router.get('/v1/dev/user/profile', tags=['Profile'], operation_id='getUserProfile', response_model=ProfileResponse, response_model_exclude_unset=True)`

### `get_screen_activity(request: Request, start_date: Optional[str] = None, end_date: Optional[str] = None, app: Optional[str] = None, limit: int = Query(100, ge=1, le=1000), cursor: Optional[str] = None, auth: ApiKeyAuth = Depends(external_read_scope('screen_activity:read')))`

`@router.get('/v1/dev/user/screen-activity', tags=['Screen Activity'], operation_id='listScreenActivity', response_model=ScreenActivityResponse)`

## Internal functions

### `_tool_call(handler, uid: str, arguments: dict, auth_context = None)`
