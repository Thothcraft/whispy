# `routers.mcp`

<small>`routers/mcp.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/mcp.py)</small>

**`_REST_RETRY_AFTER`** = `'60'`

**`MCP_REST_SCOPE_EXEMPTIONS`** = `{('GET', '/v1/mcp/oauth/grants'): 'Firebase-authenticated owner lists their OAuth grants', ('DELETE', '/v1/mcp/oauth/gra`

**`_REST_CONVERSATION_EXTRA_FIELD_PATHS`** = `['apps_results', *transcribing_hold.READ_FIELDS]`

**`_REST_CONVERSATION_DETAIL_EXTRA_FIELD_PATHS`** = `_REST_CONVERSATION_EXTRA_FIELD_PATHS + ['manual_speaker_assignments', 'manual_speaker_assignments_compressed']`


## class `_McpRoute(ExternalListCacheRoute)` *(internal)*

Ensure every 429 leaving this router carries a Retry-After hint.

The Redis-backed limiter sets its own windowed value; the in-process
fallback dependency raises a bare HTTPException(429) with no header, so
the route layer fills it in without touching an existing one.

### `get_route_handler(self)`

## class `McpStatusResponse(BaseModel)`

- **`status`** = `str`

## class `McpOauthGrantsResponse(BaseModel)`

- **`grants`** = `List[Dict[str, Any]]`
- **`connector_access`** = `Dict[str, ConnectorAccess]`

## class `McpScreenActivityRow(BaseModel)`

- **`id`** = `Optional[str]`
- **`timestamp`** = `Optional[datetime]`
- **`app_name`** = `Optional[str]`
- **`window_title`** = `Optional[str]`
- **`ocr_text`** = `Optional[str]`

## class `McpScreenActivityAppSummary(BaseModel)`

- **`count`** = `int`
- **`first_seen`** = `Optional[datetime]`
- **`last_seen`** = `Optional[datetime]`
- **`window_titles`** = `List[str]`

## class `McpScreenActivitySummaryResponse(BaseModel)`

- **`apps`** = `Dict[str, McpScreenActivityAppSummary]`
- **`total_screenshots`** = `int`
- **`coverage`** = `Optional[ScreenActivityCoverage]`

## class `UserProfile(BaseModel)`

- **`name`** = `Optional[str]`
- **`email`** = `Optional[str]`
- **`phone_number`** = `Optional[str]`
- **`profile_text`** = `Optional[str]`
- **`generated_at`** = `Optional[str]`
- **`data_sources_used`** = `Optional[int]`

## class `CleanerMemory(BaseModel)`

- **`source_at`** = `Optional[datetime]`
- **`extracted_at`** = `Optional[datetime]`
- **`id`** = `str`
- **`content`** = `str`
- **`category`** = `MemoryCategory`
- **`category_source`** = `Optional[str]`
- **`reviewed`** = `Optional[bool]`
- **`reviewed_source`** = `Optional[str]`
- **`manually_added`** = `Optional[bool]`
- **`manually_added_source`** = `Optional[str]`
- **`memory_default_memory`** = `Optional[bool]`
- **`archive_default_visible`** = `Optional[bool]`
- **`policy`** = `Optional[dict]`

## class `SearchedMemory(CleanerMemory)`

- **`relevance_score`** = `float`

## class `SimpleStructured(BaseModel)`

- **`title`** = `str`
- **`overview`** = `str`
- **`category`** = `CategoryEnum`

## class `SimpleTranscriptSegment(BaseModel)`

- **`id`** = `Optional[str]`
- **`text`** = `str`
- **`original_text`** = `Optional[str]`
- **`speaker_id`** = `Optional[int]`
- **`speaker_key`** = `Optional[str]`
- **`speaker_label`** = `Optional[str]`
- **`speaker_name`** = `Optional[str]`
- **`start`** = `float`
- **`end`** = `float`

## class `TranscriptMatchSnippet(BaseModel)`

Grep-style transcript evidence for MCP search hits (#6621).

- **`text`** = `str`
- **`segment_id`** = `Optional[str]`
- **`start`** = `Optional[float]`
- **`end`** = `Optional[float]`
- **`start_ms`** = `Optional[int]`
- **`end_ms`** = `Optional[int]`
- **`speaker_id`** = `Optional[int]`
- **`speaker_key`** = `Optional[str]`
- **`speaker_label`** = `Optional[str]`

## class `SimpleConversation(BaseModel)`

- **`id`** = `str`
- **`started_at`** = `Optional[datetime]`
- **`finished_at`** = `Optional[datetime]`
- **`structured`** = `SimpleStructured`
- **`language`** = `Optional[str]`
- **`apps_results`** = `List[AppResult]`
- **`match_snippets`** = `List[TranscriptMatchSnippet]`
- **`participants_included`** = `bool`
- **`participants`** = `List[dict]`
- **`person_ids`** = `List[str]`
- **`source`** = `Optional[str]`
- **`is_call`** = `Optional[bool]`
- **`call_platform`** = `Optional[str]`
- **`calendar_event_id`** = `Optional[str]`

## class `FullConversation(SimpleConversation)`

- **`transcript_segments`** = `List[SimpleTranscriptSegment]`
- **`truncated`** = `bool`

## class `DeletedConversation(BaseModel)`

- **`id`** = `str`
- **`deleted_at`** = `datetime`

## class `SimpleActionItem(BaseModel)`

- **`id`** = `str`
- **`description`** = `str`
- **`completed`** = `bool`
- **`created_at`** = `Optional[datetime]`
- **`due_at`** = `Optional[datetime]`
- **`completed_at`** = `Optional[datetime]`
- **`conversation_id`** = `Optional[str]`
- **`source`** = `Optional[str]`
- **`updated_at`** = `Optional[datetime]`
- **`deleted`** = `Optional[bool]`

### `__getitem__(self, item: str) -> Any`

## class `McpCreateActionItem(BaseModel)`

- **`description`** = `str`
- **`due_at`** = `Optional[datetime]`
- **`completed`** = `bool`

## class `McpUpdateActionItem(BaseModel)`

- **`description`** = `Optional[str]`
- **`due_at`** = `Optional[datetime]`

## class `SimpleChatMessage(BaseModel)`

- **`id`** = `str`
- **`text`** = `str`
- **`sender`** = `str`
- **`type`** = `Optional[str]`
- **`created_at`** = `Optional[datetime]`

## class `SimplePerson(BaseModel)`

- **`id`** = `str`
- **`name`** = `str`
- **`created_at`** = `Optional[datetime]`
- **`speech_sample_transcripts`** = `List[str]`

### `__getitem__(self, item: str) -> Any`

## class `McpPersonRenameRequest(BaseModel)`

- **`name`** = `str`

## class `McpPersonMutationResponse(BaseModel)`

- **`success`** = `bool`
- **`person_id`** = `str`
- **`name`** = `Optional[str]`
- **`dismissed`** = `Optional[bool]`

## Functions

### `get_oauth_grants(uid: str = Depends(get_current_user_id))`

`@router.get('/v1/mcp/oauth/grants', tags=['mcp'], response_model=McpOauthGrantsResponse)`

### `revoke_oauth_grant(grant_id: str, uid: str = Depends(get_current_user_id))`

`@router.delete('/v1/mcp/oauth/grants/{grant_id}', status_code=204, tags=['mcp'])`

### `create_memory(memory: Memory, auth_context: ProductAuthorizationContext = Depends(with_rate_limit_context(get_mcp_memory_default_memory_write_context, 'memories:create')))`

`@router.post('/v1/mcp/memories', tags=['mcp'], response_model=Memory)`

### `delete_memory(memory_id: str, auth_context: ProductAuthorizationContext = Depends(get_mcp_memory_default_memory_write_context))`

`@router.delete('/v1/mcp/memories/{memory_id}', tags=['mcp'], response_model=McpStatusResponse)`

### `edit_memory(memory_id: str, value: str, auth_context: ProductAuthorizationContext = Depends(get_mcp_memory_default_memory_write_context))`

`@router.patch('/v1/mcp/memories/{memory_id}', tags=['mcp'], response_model=McpStatusResponse)`

### `get_user_profile(uid: str = Depends(get_uid_with_mcp_memories_read))`

`@router.get('/v1/mcp/profile', tags=['mcp'], response_model=UserProfile)`

Omi's cached high-level user profile, if one has been generated.

### `search_memories(query: str, limit: int = 10, auth_context: ProductAuthorizationContext = Depends(get_mcp_memory_default_memory_read_context))`

`@router.get('/v1/mcp/memories/search', tags=['mcp'], response_model=List[SearchedMemory])`

### `get_memories(response: Response, request: Request = None, auth_context: ProductAuthorizationContext = Depends(get_mcp_memory_default_memory_read_context), limit: int = 25, offset: int = 0, categories: Optional[str] = None, sort: str = 'created_desc', reviewed: Optional[bool] = None, manually_added: Optional[bool] = None, updated_after: Optional[str] = None, updated_since: Optional[str] = None, include_activity: bool = False, include_sensitive: bool = True, cursor: Optional[str] = None)`

`@router.get('/v1/mcp/memories', tags=['mcp'], response_model=List[CleanerMemory])`

### `get_conversations(response: Response, start_date: Optional[datetime] = None, end_date: Optional[datetime] = None, categories: Optional[str] = None, limit: int = 100, offset: int = 0, cursor: Optional[str] = None, updated_since: Optional[str] = None, timezone: Optional[str] = None, uid: str = Depends(get_uid_with_mcp_conversations_read))`

`@router.get('/v1/mcp/conversations', response_model=List[SimpleConversation], tags=['mcp'])`

### `get_deleted_conversations(response: Response, deleted_since: Optional[str] = None, limit: int = Query(100, ge=1, le=500), cursor: Optional[str] = None, uid: str = Depends(get_uid_with_mcp_conversations_read))`

`@router.get('/v1/mcp/conversations/deleted', response_model=List[DeletedConversation], tags=['mcp'])`

Deletion feed for clients that keep copies: ``(deleted_at ASC, id ASC)``, ``X-Next-Cursor`` paging.

### `search_conversations(query: str, limit: int = 10, start_date: Optional[str] = None, end_date: Optional[str] = None, timezone: Optional[str] = None, uid: str = Depends(get_uid_with_mcp_conversations_read))`

`@router.get('/v1/mcp/conversations/search', response_model=List[SimpleConversation], tags=['mcp'])`

### `get_conversation_by_id(conversation_id: str, uid: str = Depends(get_uid_with_mcp_conversations_read))`

`@router.get('/v1/mcp/conversations/{conversation_id}', response_model=FullConversation, tags=['mcp'])`

### `get_action_items(response: Response, completed: Optional[bool] = None, due_start_date: Optional[datetime] = None, due_end_date: Optional[datetime] = None, limit: int = 100, offset: int = 0, cursor: Optional[str] = None, updated_since: Optional[str] = None, uid: str = Depends(get_uid_with_mcp_action_items_read))`

`@router.get('/v1/mcp/action-items', response_model=List[SimpleActionItem], tags=['mcp'])`

### `search_action_items(query: str, limit: int = 10, uid: str = Depends(get_uid_with_mcp_action_items_read))`

`@router.get('/v1/mcp/action-items/search', response_model=List[SimpleActionItem], tags=['mcp'])`

### `create_action_item(body: McpCreateActionItem, uid: str = Depends(with_rate_limit(get_uid_with_mcp_action_items_write, 'action_items:write')))`

`@router.post('/v1/mcp/action-items', response_model=SimpleActionItem, tags=['mcp'])`

### `complete_action_item(action_item_id: str, completed: bool = True, uid: str = Depends(with_rate_limit(get_uid_with_mcp_action_items_write, 'action_items:write')))`

`@router.post('/v1/mcp/action-items/{action_item_id}/complete', response_model=SimpleActionItem, tags=['mcp'])`

### `update_action_item(action_item_id: str, body: McpUpdateActionItem, uid: str = Depends(with_rate_limit(get_uid_with_mcp_action_items_write, 'action_items:write')))`

`@router.patch('/v1/mcp/action-items/{action_item_id}', response_model=SimpleActionItem, tags=['mcp'])`

### `delete_action_item(action_item_id: str, uid: str = Depends(with_rate_limit(get_uid_with_mcp_action_items_write, 'action_items:write')))`

`@router.delete('/v1/mcp/action-items/{action_item_id}', tags=['mcp'], response_model=McpStatusResponse)`

### `get_goals(include_inactive: bool = False, uid: str = Depends(get_uid_with_mcp_goals_read))`

`@router.get('/v1/mcp/goals', tags=['mcp'], response_model=List[Dict[str, Any]])`

### `get_chat_messages(response: Response, limit: int = 50, offset: int = 0, cursor: Optional[str] = None, uid: str = Depends(get_uid_with_mcp_chat_read))`

`@router.get('/v1/mcp/chat', response_model=List[SimpleChatMessage], tags=['mcp'])`

### `get_people(uid: str = Depends(get_uid_with_mcp_people_read))`

`@router.get('/v1/mcp/people', response_model=List[SimplePerson], tags=['mcp'])`

### `rename_person(person_id: str, request: McpPersonRenameRequest, uid: str = Depends(get_uid_with_mcp_people_rename))`

`@router.patch('/v1/mcp/people/{person_id}/name', response_model=McpPersonMutationResponse, tags=['mcp'])`

### `dismiss_person(person_id: str, uid: str = Depends(get_uid_with_mcp_people_cleanup))`

`@router.post('/v1/mcp/people/{person_id}/dismiss', response_model=McpPersonMutationResponse, responses={404: {'description': 'Person not found'}}, tags=['mcp'])`

### `get_screen_activity(response: Response, start_date: Optional[datetime] = None, end_date: Optional[datetime] = None, app: Optional[str] = None, summary: bool = False, limit: int = 200, cursor: Optional[str] = None, timezone: Optional[str] = None, timestamp_format: Optional[str] = None, uid: str = Depends(get_uid_with_mcp_screen_activity_read))`

`@router.get('/v1/mcp/screen-activity', tags=['mcp'], response_model=Union[List[McpScreenActivityRow], McpScreenActivitySummaryResponse])`

### `get_daily_summaries(response: Response, limit: int = 30, offset: int = 0, start_date: Optional[str] = None, end_date: Optional[str] = None, cursor: Optional[str] = None, timezone: Optional[str] = None, uid: str = Depends(get_uid_with_mcp_conversations_read))`

`@router.get('/v1/mcp/daily-summaries', tags=['mcp'], response_model=List[Dict[str, Any]])`

## Internal functions

### `_next_cursor_header(response: Response, next_cursor: Optional[str]) -> None`

Carry pagination state in ``X-Next-Cursor`` so list bodies stay arrays.

### `_parse_updated_since(value: Optional[str]) -> Optional[datetime]`

Parse the strict ISO-8601 ``updated_since`` input; 400 on malformed/naive.

### `_incremental_sync_unsupported(resource: str, alternative: str) -> None`

Permanent capability gate: this resource cannot serve a revision-ordered
feed at all, so the answer is a stable 400 — not a retryable 503.

### `_http_error_from_tool_error(exc: ToolExecutionError) -> HTTPException`

Map a shared-handler failure back to the REST status surface.

### `_call_tool_handler(tool_name: str, uid: str, arguments: Dict[str, Any], auth_context: Optional[ProductAuthorizationContext] = None) -> Dict[str, Any]`

Invoke the shared registry handler, translating its errors to HTTP.

### `_validate_mcp_memory(uid: str, memory_id: str) -> dict`

### `_get_user_contact(uid: str) -> dict`

Best-effort name/email/phone for the profile. Never raises — a contact
lookup failure must not break the profile response.

### `_validate_simple_action_items(items: Sequence[Any], uid: str) -> List[dict]`

Validate each action item individually so one malformed row cannot 500 the whole page.

### `_action_item_http_error(exc: ToolExecutionError) -> HTTPException`

Map a shared action-item handler error to the released REST statuses.

### `_call_action_item_handler(tool_name: str, uid: str, arguments: Dict[str, Any]) -> Dict[str, Any]`
