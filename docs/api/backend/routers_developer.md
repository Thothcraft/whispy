# `routers.developer`

<small>`routers/developer.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/developer.py)</small>

Developer-platform API (/v1/dev/*): transcript ingestion into conversations,
plus memories, action items, facts, folders, apps and people for SDK clients.

This is a released-client surface: request/response shapes are consumed by the
shipped Python CLI SDK (sdks/python-cli) and external tooling, and the
from-segments intake carries capture evidence lineage, so compatibility rules
apply here that do not apply to app-facing routes.

**`FROM_SEGMENTS_CLAIM_STALE_AFTER`** = `timedelta(minutes=15)`

**`_FROM_SEGMENTS_CONVERSATION_NAMESPACE`** = `uuid.UUID('fb2f1f36-3c84-47a4-9c62-b3f6fdb3fd13')`

**`DEVELOPER_MEMORY_ACCESS_NOT_READY`** = `'developer_memory_access_not_ready'`

**`_ASK_NO_CONTEXT`** = `"I couldn't find any of your conversations relevant to that question."`

**`_BLANK_SESSION_ID_IDENTITY_FIELDS`** = `frozenset({'source', 'started_at', 'finished_at', 'language', 'geolocation', 'transcript_segments'})`


## class `DeveloperSuccessResponse(BaseModel)`

- **`success`** = `bool`

## class `DeveloperMemory(BaseModel)`

- **`model_config`** = `ConfigDict(title='DeveloperMemory')`
- **`id`** = `str`
- **`content`** = `str`
- **`category`** = `MemoryCategory`
- **`visibility`** = `Optional[str]`
- **`tags`** = `List[str]`
- **`created_at`** = `Optional[datetime]`
- **`updated_at`** = `Optional[datetime]`
- **`manually_added`** = `bool`
- **`reviewed`** = `bool`
- **`user_review`** = `Optional[bool]`
- **`edited`** = `bool`
- **`scoring`** = `Optional[str]`

### `coerce_id(cls, value)`

`@field_validator('id', mode='before')`

### `coerce_content(cls, value)`

`@field_validator('content', mode='before')`

### `coerce_category(cls, value)`

`@field_validator('category', mode='before')`

### `coerce_visibility(cls, value)`

`@field_validator('visibility', mode='before')`

### `coerce_tags(cls, value)`

`@field_validator('tags', mode='before')`

### `coerce_datetime(cls, value)`

`@field_validator('created_at', 'updated_at', mode='before')`

### `coerce_bool(cls, value)`

`@field_validator('manually_added', 'reviewed', 'edited', mode='before')`

### `coerce_optional_bool(cls, value)`

`@field_validator('user_review', mode='before')`

### `coerce_scoring(cls, value)`

`@field_validator('scoring', mode='before')`

## class `DeveloperMemoryVectorItem(BaseModel)`

- **`model_config`** = `ConfigDict(extra='allow')`
- **`id`** = `str`
- **`content`** = `str`
- **`category`** = `Optional[str]`
- **`relevance_score`** = `Optional[float]`

## class `DeveloperMemoryVectorPolicy(BaseModel)`

- **`consumer`** = `str`
- **`app_has_default_memory_grant`** = `bool`
- **`archive_capability`** = `bool`
- **`raw_provenance_capability`** = `bool`

## class `DeveloperMemoryVectorSearchResponse(BaseModel)`

- **`items`** = `List[DeveloperMemoryVectorItem]`
- **`returned_count`** = `int`
- **`archive_default_visible`** = `bool`
- **`effective_limit`** = `int`
- **`search_coverage`** = `str`
- **`message`** = `Optional[str]`
- **`policy`** = `DeveloperMemoryVectorPolicy`

## class `CreateMemoryRequest(BaseModel)`

- **`model_config`** = `ConfigDict(title='CreateMemoryRequest')`
- **`content`** = `str`
- **`category`** = `Optional[MemoryCategory]`
- **`visibility`** = `str`
- **`tags`** = `List[str]`

## class `UpdateMemoryRequest(BaseModel)`

- **`model_config`** = `ConfigDict(title='UpdateMemoryRequest')`
- **`content`** = `Optional[str]`
- **`visibility`** = `Optional[str]`
- **`tags`** = `Optional[List[str]]`
- **`category`** = `Optional[MemoryCategory]`

## class `BatchMemoriesRequest(BaseModel)`

- **`model_config`** = `ConfigDict(title='BatchMemoriesRequest')`
- **`memories`** = `List[CreateMemoryRequest]`

## class `BatchMemoriesResponse(BaseModel)`

- **`model_config`** = `ConfigDict(title='BatchMemoriesResponse')`
- **`memories`** = `List[DeveloperMemory]`
- **`created_count`** = `int`

## class `ActionItemResponse(BaseModel)`

- **`model_config`** = `ConfigDict(title='DeveloperActionItem')`
- **`id`** = `str`
- **`description`** = `str`
- **`completed`** = `bool`
- **`created_at`** = `Optional[datetime]`
- **`updated_at`** = `Optional[datetime]`
- **`due_at`** = `Optional[datetime]`
- **`completed_at`** = `Optional[datetime]`
- **`conversation_id`** = `Optional[str]`

## class `CreateActionItemRequest(BaseModel)`

- **`model_config`** = `ConfigDict(title='CreateActionItemRequest')`
- **`description`** = `str`
- **`completed`** = `bool`
- **`due_at`** = `Optional[datetime]`

## class `UpdateActionItemRequest(BaseModel)`

- **`model_config`** = `ConfigDict(title='UpdateActionItemRequest')`
- **`description`** = `Optional[str]`
- **`completed`** = `Optional[bool]`
- **`due_at`** = `Optional[datetime]`

### `description_cannot_be_blank(cls, value: Optional[str]) -> Optional[str]`

`@field_validator('description')` `@classmethod`

## class `BatchActionItemsRequest(BaseModel)`

- **`model_config`** = `ConfigDict(title='BatchActionItemsRequest')`
- **`action_items`** = `List[CreateActionItemRequest]`

## class `BatchActionItemsResponse(BaseModel)`

- **`model_config`** = `ConfigDict(title='BatchActionItemsResponse')`
- **`action_items`** = `List[ActionItemResponse]`
- **`created_count`** = `int`

## class `ActionItem(BaseModel)`

- **`model_config`** = `ConfigDict(title='DeveloperConversationActionItem')`
- **`description`** = `str`
- **`completed`** = `bool`
- **`created_at`** = `Optional[datetime]`
- **`updated_at`** = `Optional[datetime]`
- **`due_at`** = `Optional[datetime]`
- **`completed_at`** = `Optional[datetime]`
- **`conversation_id`** = `Optional[str]`

## class `Event(BaseModel)`

- **`model_config`** = `ConfigDict(title='DeveloperConversationEvent')`
- **`title`** = `str`
- **`description`** = `str`
- **`start`** = `datetime`
- **`duration`** = `int`
- **`created`** = `bool`

## class `SimpleStructured(BaseModel)`

- **`model_config`** = `ConfigDict(title='DeveloperConversationStructured')`
- **`title`** = `str`
- **`overview`** = `str`
- **`emoji`** = `str`
- **`category`** = `CategoryEnum`
- **`action_items`** = `List[ActionItem]`
- **`events`** = `List[Event]`

## class `Conversation(BaseModel)`

- **`model_config`** = `ConfigDict(title='DeveloperConversation')`
- **`id`** = `str`
- **`created_at`** = `datetime`
- **`started_at`** = `Optional[datetime]`
- **`finished_at`** = `Optional[datetime]`
- **`structured`** = `SimpleStructured`
- **`language`** = `Optional[str]`
- **`source`** = `Optional[str]`
- **`transcript_segments`** = `Optional[List[SimpleTranscriptSegment]]`
- **`transcript_included`** = `bool`
- **`participants_included`** = `bool`
- **`participants`** = `List[dict]`
- **`person_ids`** = `List[str]`
- **`geolocation`** = `Optional[Geolocation]`
- **`folder_id`** = `Optional[str]`
- **`folder_name`** = `Optional[str]`

## class `CreateConversationRequest(BaseModel)`

- **`model_config`** = `ConfigDict(title='CreateConversationRequest')`
- **`text`** = `str`
- **`text_source`** = `ExternalIntegrationConversationSource`
- **`text_source_spec`** = `Optional[str]`
- **`started_at`** = `Optional[datetime]`
- **`finished_at`** = `Optional[datetime]`
- **`language`** = `Optional[str]`
- **`geolocation`** = `Optional[GeolocationInput]`

### `read_naive_timestamp_as_utc(cls, value: Optional[datetime]) -> Optional[datetime]`

`@field_validator('started_at', 'finished_at')` `@classmethod`

## class `ConversationResponse(BaseModel)`

- **`model_config`** = `ConfigDict(title='ConversationCreateResponse')`
- **`id`** = `str`
- **`status`** = `str`
- **`discarded`** = `bool`
- **`meeting_treatment_eligible`** = `bool`
- **`processing_deferred`** = `bool`

### `serialize_processing_deferred(self, handler)`

`@model_serializer(mode='wrap')`

## class `UpdateConversationRequest(BaseModel)`

- **`model_config`** = `ConfigDict(title='UpdateConversationRequest')`
- **`title`** = `Optional[str]`
- **`discarded`** = `Optional[bool]`

### `title_cannot_be_blank(cls, value: Optional[str]) -> Optional[str]`

`@field_validator('title')` `@classmethod`

## class `DeveloperFolder(BaseModel)`

- **`model_config`** = `ConfigDict(title='DeveloperFolder')`
- **`id`** = `str`
- **`name`** = `str`
- **`description`** = `Optional[str]`
- **`color`** = `str`
- **`icon`** = `str`
- **`created_at`** = `datetime`
- **`updated_at`** = `datetime`
- **`order`** = `int`
- **`is_default`** = `bool`
- **`is_system`** = `bool`
- **`conversation_count`** = `int`

## class `DeveloperAskRequest(BaseModel)`

- **`question`** = `str`
- **`limit`** = `int`
- **`timezone`** = `str`

### `validate_timezone(cls, value: str) -> str`

`@field_validator('timezone')` `@classmethod`

## class `DeveloperAskSource(BaseModel)`

- **`id`** = `str`
- **`title`** = `str`
- **`created_at`** = `Optional[datetime]`

## class `DeveloperAskResponse(BaseModel)`

- **`answer`** = `str`
- **`sources`** = `List[DeveloperAskSource]`

## class `GoalType(str, Enum)`

- **`boolean`** = `'boolean'`
- **`scale`** = `'scale'`
- **`numeric`** = `'numeric'`

## class `GoalResponse(BaseModel)`

- **`model_config`** = `ConfigDict(title='DeveloperGoal')`
- **`id`** = `str`
- **`goal_id`** = `str`
- **`title`** = `str`
- **`desired_outcome`** = `str`
- **`why_it_matters`** = `Optional[str]`
- **`success_criteria`** = `List[str]`
- **`horizon_at`** = `Optional[datetime]`
- **`status`** = `str`
- **`focus_rank`** = `Optional[int]`
- **`metric`** = `Optional[GoalMetric]`
- **`source`** = `str`
- **`goal_type`** = `str`
- **`target_value`** = `float`
- **`current_value`** = `float`
- **`min_value`** = `float`
- **`max_value`** = `float`
- **`unit`** = `Optional[str]`
- **`is_active`** = `bool`
- **`created_at`** = `datetime`
- **`updated_at`** = `datetime`

## class `CreateGoalRequest(BaseModel)`

- **`model_config`** = `ConfigDict(title='CreateGoalRequest', allow_inf_nan=False)`
- **`title`** = `str`
- **`desired_outcome`** = `Optional[str]`
- **`why_it_matters`** = `Optional[str]`
- **`success_criteria`** = `List[str]`
- **`horizon_at`** = `Optional[datetime]`
- **`goal_type`** = `Optional[GoalType]`
- **`target_value`** = `Optional[float]`
- **`current_value`** = `Optional[float]`
- **`min_value`** = `Optional[float]`
- **`max_value`** = `Optional[float]`
- **`unit`** = `Optional[str]`

## class `UpdateGoalRequest(BaseModel)`

- **`model_config`** = `ConfigDict(title='UpdateGoalRequest', allow_inf_nan=False)`
- **`title`** = `Optional[str]`
- **`desired_outcome`** = `Optional[str]`
- **`why_it_matters`** = `Optional[str]`
- **`success_criteria`** = `Optional[List[str]]`
- **`horizon_at`** = `Optional[datetime]`
- **`target_value`** = `Optional[float]`
- **`current_value`** = `Optional[float]`
- **`min_value`** = `Optional[float]`
- **`max_value`** = `Optional[float]`
- **`unit`** = `Optional[str]`

### `required_text_cannot_be_null_or_blank(cls, value: Optional[str]) -> str`

`@field_validator('title', 'desired_outcome')` `@classmethod`

### `success_criteria_cannot_be_null(cls, value: Optional[List[str]]) -> List[str]`

`@field_validator('success_criteria')` `@classmethod`

### `required_metric_values_cannot_be_null(cls, value: Optional[float]) -> float`

`@field_validator('target_value', 'current_value')` `@classmethod`

## Functions

### `get_memories(auth_context: ProductAuthorizationContext = Depends(get_developer_memory_default_memory_read_context), limit: int = 25, offset: int = 0, categories: Optional[str] = None, request: Request = None, response: Response = None)`

`@router.get('/v1/dev/user/memories', tags=['Memories'], response_model=List[DeveloperMemory], operation_id='listMemories')`

### `search_memories_vector(auth_context: ProductAuthorizationContext = Depends(get_developer_memory_default_memory_read_context), query: str = Query(..., min_length=1), limit: int = Query(10, ge=1, le=100))`

`@router.get('/v1/dev/user/memories/vector/search', tags=['developer'], response_model=DeveloperMemoryVectorSearchResponse)`

Search developer-readable default memory memory through hydrated vector candidates.

This narrow developer API vector endpoint fails closed unless the authenticated
Developer API app/key has a verified memories.read scope and a persisted app/key
default-read grant. Vector hits are hydrated through the universal repository
against authoritative
`users/{uid}/memory_items` before returning results, so stale Short-term and
Archive remain unavailable by default.

### `create_memory(request: CreateMemoryRequest, auth_context: ProductAuthorizationContext = Depends(get_developer_memory_default_memory_create_context))`

`@router.post('/v1/dev/user/memories', response_model=DeveloperMemory, tags=['Memories'], operation_id='createMemory')`

Create a new memory for the authenticated user.

- **content**: The content of the memory (1-500 characters)
- **category**: Memory category (auto-categorized if not provided)
- **visibility**: Visibility: public or private (default: private)
- **tags**: List of tags associated with the memory

A memory is identified by its text. Sending text the user already has (ignoring surrounding
whitespace; case-sensitive) returns that memory unchanged, so retries are safe without extra
headers. Use PATCH to change an existing memory's fields. After a delete, the same text creates
a new memory.

### `create_memories_batch(request: BatchMemoriesRequest, auth_context: ProductAuthorizationContext = Depends(get_developer_memory_default_memory_batch_write_context))`

`@router.post('/v1/dev/user/memories/batch', response_model=BatchMemoriesResponse, tags=['Memories'], operation_id='createMemoriesBatch')`

Create multiple memories in a batch.

- **memories**: List of memories to create (max 25)

Items follow the single-create rule: text the user already has returns the existing memory at
that position, so a retried batch creates nothing twice. `created_count` is the number of
memories returned.

### `delete_memory(memory_id: str, auth_context: ProductAuthorizationContext = Depends(get_developer_memory_default_memory_write_context))`

`@router.delete('/v1/dev/user/memories/{memory_id}', tags=['Memories'], operation_id='deleteMemory', response_model=DeveloperSuccessResponse)`

Delete a memory by ID.

- **memory_id**: The ID of the memory to delete

### `update_memory(memory_id: str, request: UpdateMemoryRequest, auth_context: ProductAuthorizationContext = Depends(get_developer_memory_default_memory_write_context))`

`@router.patch('/v1/dev/user/memories/{memory_id}', response_model=DeveloperMemory, tags=['Memories'], operation_id='updateMemory')`

Update a memory's content, visibility, tags, or category.

- **memory_id**: The ID of the memory to update
- **content**: New content for the memory (optional)
- **visibility**: New visibility: public or private (optional)
- **tags**: New tags for the memory (optional)
- **category**: New category for the memory (optional)

### `get_action_items(uid: str = Depends(get_uid_with_action_items_read), auth: ApiKeyAuth = Depends(get_api_key_auth), conversation_id: Optional[str] = None, completed: Optional[bool] = None, start_date: Optional[datetime] = None, end_date: Optional[datetime] = None, limit: int = 100, offset: int = 0, request: Request = None, response: Response = None)`

`@router.get('/v1/dev/user/action-items', tags=['Action Items'], response_model=List[ActionItemResponse], operation_id='listActionItems')`

Get action items with optional filters. Locked action items are excluded.

- **conversation_id**: Filter by conversation ID (None for standalone items)
- **completed**: Filter by completion status
- **start_date**: Filter by start date (inclusive)
- **end_date**: Filter by end date (inclusive)
- **limit**: Maximum number of items to return
- **offset**: Number of items to skip

### `create_action_item(request: CreateActionItemRequest, uid: str = Depends(get_uid_with_action_items_write))`

`@router.post('/v1/dev/user/action-items', response_model=ActionItemResponse, tags=['Action Items'], operation_id='createActionItem')`

Create a new action item for the authenticated user.

- **description**: The action item description (1-500 characters)
- **completed**: Whether the action item is completed (default: False)
- **due_at**: Optional due date in ISO 8601 format with timezone

### `create_action_items_batch(request: BatchActionItemsRequest, uid: str = Depends(get_uid_with_action_items_write))`

`@router.post('/v1/dev/user/action-items/batch', response_model=BatchActionItemsResponse, tags=['Action Items'], operation_id='createActionItemsBatch')`

Create multiple action items in a batch.

- **action_items**: List of action items to create (max 50)

### `delete_action_item(action_item_id: str, uid: str = Depends(get_uid_with_action_items_write))`

`@router.delete('/v1/dev/user/action-items/{action_item_id}', tags=['Action Items'], operation_id='deleteActionItem', response_model=DeveloperSuccessResponse)`

Delete an action item by ID.

- **action_item_id**: The ID of the action item to delete

### `update_action_item(action_item_id: str, request: UpdateActionItemRequest, uid: str = Depends(get_uid_with_action_items_write))`

`@router.patch('/v1/dev/user/action-items/{action_item_id}', response_model=ActionItemResponse, tags=['Action Items'], operation_id='updateActionItem')`

Update an action item.

- **action_item_id**: The ID of the action item to update
- **description**: New description (optional)
- **completed**: New completion status (optional)
- **due_at**: New due date (optional, set to null to remove)

### `get_developer_daily_summaries(limit: int = Query(30, ge=1, le=100), offset: int = Query(0, ge=0), start_date: Optional[str] = Query(default=None, pattern='^\\d{4}-\\d{2}-\\d{2}$'), end_date: Optional[str] = Query(default=None, pattern='^\\d{4}-\\d{2}-\\d{2}$'), auth: ApiKeyAuth = Depends(get_auth_with_conversations_read), request: Request = None)`

`@router.get('/v1/dev/user/daily-summaries', response_model=DailySummariesResponse, tags=['Daily Summaries'], operation_id='listDailySummaries')`

List the authenticated user's stored daily recaps.

Daily summaries are derived from conversations, so this read uses the same
`conversations:read` scope and aggregate read budget as conversation lists.

### `get_developer_daily_summary(summary_id: str, auth: ApiKeyAuth = Depends(get_auth_with_conversation_detail_read), request: Request = None)`

`@router.get('/v1/dev/user/daily-summaries/{summary_id}', response_model=DailySummaryResponse, tags=['Daily Summaries'], operation_id='getDailySummary')`

Get one stored daily recap by ID.

### `get_user_folders(uid: str = Depends(get_uid_with_conversations_read))`

`@router.get('/v1/dev/user/folders', response_model=List[DeveloperFolder], tags=['Folders'], operation_id='listFolders')`

Get all folders for the authenticated user.

This endpoint is strictly read-only and returns an empty list if the user has no folders.
Unlike the internal `/v1/folders` endpoint, it does NOT call `initialize_system_folders`,
because doing so under a `conversations:read` scope would silently write to Firestore
(violating the read-only contract) and opens a TOCTOU window where concurrent first
requests can race past the outer empty-check and create duplicate system folders.

System folders (Work, Personal, Social) are still initialized lazily through other paths:
- The mobile app calls the internal `GET /v1/folders` whenever the conversations screen
  is rendered (`app/lib/pages/conversations/conversations_page.dart`), which triggers
  `initialize_system_folders` on first access.
- The conversation post-processing pipeline calls `initialize_system_folders` whenever
  a new conversation is created (`backend/utils/conversations/process_conversation.py`).

In practice, any user who can issue a Developer API key has already gone through one of
those paths, so the empty-list case here only affects users who have never opened the
conversations tab nor created a single conversation.

### `ask_conversations(request: DeveloperAskRequest, uid: str = Depends(get_uid_with_conversations_read_ask))`

`@router.post('/v1/dev/user/ask', response_model=DeveloperAskResponse, tags=['Conversations'], operation_id='ask')`

Answer a natural-language question grounded in the user's own conversations.

Semantically searches the user's conversations for the question, then synthesizes a
cited answer from the most relevant ones — the same retrieval + RAG the chat surface
uses, exposed for headless / Developer-API callers (CLI, CI, scripts). Read-only:
it never writes; discarded conversations are excluded from retrieval and locked
conversations are re-checked on the authoritative record before any go to the LLM.

### `get_conversations(start_date: Optional[datetime] = None, end_date: Optional[datetime] = None, categories: Optional[str] = None, limit: int = 25, offset: int = 0, include_transcript: bool = False, folder_id: Optional[str] = Query(default=None, min_length=1), starred: Optional[bool] = None, uid: ApiKeyAuth = Depends(get_auth_with_conversations_read), request: Request = None, response: Response = None, cursor: Optional[str] = None)`

`@router.get('/v1/dev/user/conversations', response_model=List[Conversation], tags=['Conversations'], operation_id='listConversations')`

Get conversations with optional transcript inclusion.

- **include_transcript**: If True, includes full transcript_segments in the response
- **folder_id**: Filter by folder ID (must be a non-empty string if provided)
- **starred**: Filter by starred status (true/false)

### `create_conversation(request: CreateConversationRequest, uid: str = Depends(get_uid_with_conversations_write))`

`@router.post('/v1/dev/user/conversations', response_model=ConversationResponse, tags=['Conversations'], operation_id='createConversation')`

Create a new conversation from text for the authenticated user.

This endpoint processes the provided text through the full conversation pipeline:
- Generates structured data (title, overview, category, emoji)
- Extracts action items (with deduplication)
- Extracts memories (with quality filtering)
- Determines if conversation should be discarded
- Triggers app integrations
- Triggers webhooks

**Request Parameters:**
- **text**: The conversation text/transcript (1-100,000 characters)
- **text_source**: Source type - audio_transcript, message, or other_text (default: other_text)
- **text_source_spec**: Additional source info (e.g., 'email', 'slack')
- **started_at**: When conversation started (defaults to now)
- **finished_at**: When conversation finished (defaults to started_at + 5 minutes)
- **language**: Language code (default: 'en')
- **geolocation**: Optional geolocation data

**Response:**
- Returns the created conversation ID and status
- Use GET /v1/dev/user/conversations/{id} to retrieve full details

### `get_conversation_endpoint(conversation_id: str, include_transcript: bool = False, uid: ApiKeyAuth = Depends(get_auth_with_conversation_detail_read), request: Request = None, response: Response = None)`

`@router.get('/v1/dev/user/conversations/{conversation_id}', response_model=Conversation, tags=['Conversations'], operation_id='getConversation')`

Get a single conversation by ID.

- **conversation_id**: The ID of the conversation to retrieve
- **include_transcript**: If True, includes full transcript_segments in the response

### `create_conversation_from_segments_user(request: CreateConversationFromTranscriptRequest, http_request: Request, uid: str = Depends(with_rate_limit(get_current_user_uid, 'conversations:from-segments')))`

`@router.post('/v1/conversations/from-segments', response_model=ConversationResponse, tags=['conversations'])`

Create a conversation from already-transcribed segments (Firebase-authed).

Used by clients that transcribe ON-DEVICE (e.g. the macOS desktop app with Parakeet) and need
the conversation persisted, processed (memories/summaries), and synced across devices — exactly
like a cloud-transcribed conversation, but without the live `/v4/listen` websocket.

### `create_conversation_from_segments(request: CreateConversationFromTranscriptRequest, http_request: Request, uid: str = Depends(get_uid_with_conversations_from_segments_write))`

`@router.post('/v1/dev/user/conversations/from-segments', response_model=ConversationResponse, tags=['Conversations'], operation_id='createConversationFromSegments')`

Create a new conversation from structured transcript segments.

This endpoint is for advanced integrations that have speaker diarization and timing information.
It processes the transcript segments through the full conversation pipeline.

**Transcript Segments:**
- **text**: The text spoken (required)
- **speaker**: Speaker identifier like 'SPEAKER_00', 'SPEAKER_01' (default: 'SPEAKER_00')
- **speaker_id**: Numeric speaker ID (auto-calculated from speaker if not provided)
- **is_user**: Whether this segment is from the user (default: False)
- **person_id**: ID of known person speaking (optional)
- **start**: Start time in seconds, e.g., 0.0, 1.5, 60.2 (required)
- **end**: End time in seconds, e.g., 1.5, 3.0, 65.8 (required)

**Other Parameters:**
- **source**: Source of conversation (default: external_integration). Options:
  - omi, friend, openglass, phone, desktop, apple_watch, bee, plaud, frame, etc.
- **started_at**: When conversation started (defaults to now)
- **finished_at**: When conversation finished (calculated from last segment if not provided)
- **language**: Language code (default: 'en')
- **geolocation**: Optional geolocation data
- **folder_id**: Optional ID of one of your folders (from GET /v1/dev/user/folders); skips AI folder assignment
- **calendar_meeting_context**: Optional calendar meeting (title, participants, start_time, duration_minutes,
  notes…) used as context for the summary

**Example:**
```json
{
  "transcript_segments": [
    {
      "text": "Hey, how are you doing?",
      "speaker": "SPEAKER_00",
      "is_user": true,
      "start": 0.0,
      "end": 2.5
    },
    {
      "text": "I'm doing great, thanks!",
      "speaker": "SPEAKER_01",
      "is_user": false,
      "start": 2.8,
      "end": 5.2
    }
  ],
  "source": "phone",
  "language": "en"
}
```

### `delete_conversation_endpoint(conversation_id: str, uid: str = Depends(get_uid_with_conversations_write))`

`@router.delete('/v1/dev/user/conversations/{conversation_id}', tags=['Conversations'], operation_id='deleteConversation', response_model=DeveloperSuccessResponse)`

Delete a conversation by ID.

This also deletes any associated photos in the conversation's subcollection.

- **conversation_id**: The ID of the conversation to delete

### `update_conversation_endpoint(conversation_id: str, request: UpdateConversationRequest, uid: str = Depends(get_uid_with_conversations_write))`

`@router.patch('/v1/dev/user/conversations/{conversation_id}', response_model=Conversation, tags=['Conversations'], operation_id='updateConversation')`

Update a conversation's title or discard status.

- **conversation_id**: The ID of the conversation to update
- **title**: New title for the conversation (optional)
- **discarded**: Whether the conversation is discarded (optional)

### `get_goals(uid: str = Depends(get_uid_with_goals_read), limit: int = 10, include_inactive: bool = False)`

`@router.get('/v1/dev/user/goals', tags=['Goals'], response_model=List[GoalResponse], operation_id='listGoals')`

Get user goals.

- **limit**: Maximum number of goals to return
- **include_inactive**: If True, includes inactive/completed goals

### `get_goal(goal_id: str, uid: str = Depends(get_uid_with_goals_read), auth: ApiKeyAuth = Depends(get_api_key_auth), request: Request = None)`

`@router.get('/v1/dev/user/goals/{goal_id}', tags=['Goals'], response_model=GoalResponse, operation_id='getGoal')`

Get a single goal by ID.

- **goal_id**: The ID of the goal to retrieve

### `create_goal(request: CreateGoalRequest, uid: str = Depends(get_uid_with_goals_write))`

`@router.post('/v1/dev/user/goals', tags=['Goals'], response_model=GoalResponse, operation_id='createGoal')`

Create a durable goal. Metrics are optional and other goals are never changed implicitly.

- **title**: The goal title/description (1-500 characters)
- **goal_type**: Optional metric type: boolean, scale, or numeric
- **target_value**: Optional target value
- **current_value**: Optional current progress
- **min_value**: Optional minimum scale value
- **max_value**: Optional maximum scale value
- **unit**: Optional unit label (e.g., 'users', 'points')

Omit all metric fields to create a qualitative goal.

### `update_goal(goal_id: str, request: UpdateGoalRequest, uid: str = Depends(get_uid_with_goals_write))`

`@router.patch('/v1/dev/user/goals/{goal_id}', tags=['Goals'], response_model=GoalResponse, operation_id='updateGoal')`

Update a goal.

- **goal_id**: The ID of the goal to update
- **title**: New title (optional)
- **target_value**: New target value (optional)
- **current_value**: New progress value (optional)
- **min_value**: New minimum value (optional)
- **max_value**: New maximum value (optional)
- **unit**: New unit label (optional)

### `update_goal_progress(goal_id: str, current_value: float = Query(..., description='New progress value', allow_inf_nan=False), uid: str = Depends(get_uid_with_goals_write))`

`@router.patch('/v1/dev/user/goals/{goal_id}/progress', tags=['Goals'], response_model=GoalResponse, operation_id='updateGoalProgress')`

Update the progress value of a goal.

- **goal_id**: The ID of the goal to update
- **current_value**: New progress value (query parameter)

### `get_goal_history(goal_id: str, days: HistoryDays = 30, uid: str = Depends(get_uid_with_goals_read)) -> List[dict]`

`@router.get('/v1/dev/user/goals/{goal_id}/history', tags=['Goals'], operation_id='listGoalHistory', response_model=List[GoalHistoryEntryResponse])`

Get progress history for a goal.

- **goal_id**: The ID of the goal
- **days**: Number of days of history to return (max 365, default 30)

### `delete_goal(goal_id: str, uid: str = Depends(get_uid_with_goals_write))`

`@router.delete('/v1/dev/user/goals/{goal_id}', tags=['Goals'], operation_id='deleteGoal', response_model=DeveloperSuccessResponse)`

Delete a goal by ID.

- **goal_id**: The ID of the goal to delete

## Internal functions

### `_developer_memory_access_not_ready_detail(reason: Optional[str]) -> dict`

### `_developer_request_ip(request: Request) -> Optional[str]`

### `_audit_developer_read(*, request: Optional[Request], auth: ApiKeyAuth, operation: str, status: int, limit: Optional[int] = None, offset: Optional[int] = None, include_transcript: Optional[bool] = None, returned_count: Optional[int] = None, resource_id: Optional[str] = None)`

### `_coerce_required_memory_id(value) -> str`

### `_coerce_optional_memory_datetime(value) -> Optional[datetime]`

### `_optional_patch_text(value: Optional[str], field_name: str) -> Optional[str]`

Shared guard for optional PATCH text fields: an omitted field (None) leaves the stored value
unchanged, but a provided value must contain non-whitespace text and is stored stripped (#13933).

### `_ask_context_from_conversations(conversations: List[Conversation]) -> str`

### `_from_segments_conversation_id(uid: str, client_session_id: str) -> str`

### `_derived_client_session_id(uid: str, request: CreateConversationFromTranscriptRequest) -> str`

Stable retry identity for uploads whose client persisted a blank session id.

These clients resend byte-identical requests (BasedHardware/omi#15500), so a
digest of the recording's own facts is identical on every retry while a
different recording — different segments or clock — digests apart.

### `_is_stale_from_segments_claim(conversation: dict, client_session_id: str, now: datetime) -> bool`

### `_conversation_response_from_data(conversation: dict) -> ConversationResponse`

### `_projection_provenance_for_log(raw: Any) -> tuple[str, str, str]`

Pull and sanitize provenance for logs. Never raises; never returns body text.

Rejected-payload provenance is untrusted input. Control characters (including
newlines), non-strings, and oversize values are bounded or replaced so the
warning stays one line and cannot inject a forged log entry.

### `_log_client_projection_rejected(reason: str, raw: Any) -> None`

Content-free reject log. Provenance is sanitized; never transcript or body.

### `_parse_client_projection(raw: Any) -> Optional[ClientProcessing]`

Validate an untrusted projection payload. Invalid means drop, never 422.

### `_bind_projection_to_segments(projection: ClientProcessing, segments: Any, raw: Any, *, stored: bool) -> Optional[ClientProcessing]`

Bind a projection to a transcript, or drop it.

``stored`` says whether these segments came off a persisted row. A stored
row must bind through ``transcript_sha256_for_binding``, which refuses a
legacy row whose identity was written before canonicalization: there, a
matching digest would not imply matching rendered attribution. Request
segments have already been canonicalized by ingest. Both paths share the
fail-closed scope guard without changing the client-reproducible encoding.

### `_accepted_client_projection(request: CreateConversationFromTranscriptRequest, segments: List[TranscriptSegment]) -> Optional[ClientProcessing]`

Bind a client projection to the stored transcript, or drop it.

Schema failure and hash mismatch are not request errors: the conversation
still lands, with the projection discarded and the coordinator retaining
ordinary funded processing or raw budget deferral. The warning is content-free (reason plus provenance
only — never transcript or body). Provenance itself may be missing.
The digest is over ``segments`` — the canonical rows ingest persists —
so a client hashing the same canonicalization as ``canonical_segment``
matches what is stored and later rendered.

### `_bind_late_client_projection(uid: str, existing_conversation: dict, request: CreateConversationFromTranscriptRequest) -> dict`

Idempotency hit: bind a late projection to the stored transcript.

Updates only ``client_processing``. Never touches ``structured``, never
re-runs processing, never re-enters the coordinator. Invalid, mismatched,
or missing projection: return the existing document unchanged.
The write re-checks the digest against the transactional snapshot so a
T2 segment update cannot resurrect a T1 projection.

### `_apply_late_from_segments_context(uid: str, existing_conversation: dict, request: CreateConversationFromTranscriptRequest) -> dict`

Idempotency hit: bind a folder or calendar context the retry carries.

The first attempt's 200 can be lost to a timeout while the row still lands,
and the client re-sends the same ``client_session_id`` with the folder and
calendar context it built. Returning early from the idempotency branch used
to throw both away, leaving the conversation in the AI-assigned folder with
no meeting block on its summary.

### `_create_conversation_from_segments(uid: str, request: CreateConversationFromTranscriptRequest, **kwargs) -> ConversationResponse`

### `_ingest_conversation_from_segments(uid: str, request: CreateConversationFromTranscriptRequest, *, client_device_id: Optional[str] = None, client_platform: Optional[str] = None, client_kind: Optional[str] = None, app_build: Optional[str] = None) -> ConversationResponse`

Shared impl: validate already-transcribed segments, build a CreateConversation, run the full
processing pipeline (title, memories, action items, sync), and return the result. Used by both
the developer-API-key endpoint and the Firebase-authed user endpoint (on-device transcription).

### `_serialize_goal_datetimes(goal: dict) -> dict`

Convert datetime objects to ISO strings for JSON serialization.
