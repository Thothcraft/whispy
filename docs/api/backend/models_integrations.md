# `models.integrations`

<small>`models/integrations.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/integrations.py)</small>

## class `ConversationTimestampRange(BaseModel)`

- **`start`** = `int`
- **`end`** = `int`

## class `ScreenPipeCreateConversation(BaseModel)`

- **`request_id`** = `str`
- **`source`** = `str`
- **`text`** = `str`
- **`timestamp_range`** = `ConversationTimestampRange`

## class `ExternalIntegrationMemorySource(str, Enum)`

- **`email`** = `'email'`
- **`post`** = `'social_post'`
- **`other`** = `'other'`

## class `ExternalIntegrationMemory(BaseModel)`

- **`content`** = `str`
- **`tags`** = `Optional[List[str]]`
- **`source_id`** = `Optional[str]`
- **`source_url`** = `Optional[str]`
- **`artifact_ref`** = `Optional[Dict[str, Any]]`

## class `ExternalIntegrationCreateMemory(BaseModel)`

- **`text`** = `Optional[str]`
- **`text_source`** = `ExternalIntegrationMemorySource`
- **`text_source_spec`** = `Optional[str]`
- **`source_id`** = `Optional[str]`
- **`source_url`** = `Optional[str]`
- **`artifact_ref`** = `Optional[Dict[str, Any]]`
- **`app_id`** = `Optional[str]`
- **`memories`** = `Optional[List[ExternalIntegrationMemory]]`

## class `IntegrationNotificationResponse(BaseModel)`

- **`status`** = `str`

## class `ConversationCreateResponse(BaseModel)`

- **`status`** = `str`
- **`conversation_id`** = `str`

## class `MemoryItem(MemoryDB)`

Memory item model that extends MemoryDB for API responses

Nested classes: `Config`

## class `MemoriesResponse(BaseModel)`

- **`memories`** = `List[MemoryItem]`

## class `ActionItem(BaseModel)`

- **`description`** = `str`
- **`completed`** = `bool`
- **`exported`** = `bool`
- **`export_date`** = `Optional[datetime]`
- **`export_platform`** = `Optional[str]`

## class `Event(BaseModel)`

- **`title`** = `str`
- **`description`** = `str`
- **`start`** = `datetime`
- **`duration`** = `int`
- **`created`** = `bool`

### `as_dict_cleaned_dates(self) -> dict[str, Any]`

## class `ConversationItemStructured(BaseModel)`

- **`title`** = `str`
- **`overview`** = `str`
- **`emoji`** = `str`
- **`category`** = `str`
- **`action_items`** = `List[ActionItem]`
- **`events`** = `List[Event]`

## class `ConversationItemGeolocation(BaseModel)`

- **`google_place_id`** = `Optional[str]`
- **`latitude`** = `float`
- **`longitude`** = `float`
- **`address`** = `Optional[str]`
- **`location_type`** = `Optional[str]`

## class `ConversationItemTranscriptSegment(BaseModel)`

- **`text`** = `str`
- **`speaker`** = `Optional[str]`
- **`is_user`** = `bool`
- **`person_id`** = `Optional[str]`
- **`start`** = `float`
- **`end`** = `float`

## class `ConversationItem(BaseModel)`

- **`id`** = `str`
- **`created_at`** = `datetime`
- **`started_at`** = `Optional[datetime]`
- **`finished_at`** = `Optional[datetime]`
- **`source`** = `str`
- **`structured`** = `Optional[ConversationItemStructured]`
- **`transcript_segments`** = `Optional[List[ConversationItemTranscriptSegment]]`
- **`discarded`** = `Optional[bool]`
- **`app_id`** = `Optional[str]`
- **`language`** = `Optional[str]`
- **`external_data`** = `Optional[Dict[str, Any]]`
- **`geolocation`** = `Optional[ConversationItemGeolocation]`
- **`status`** = `Optional[str]`
- **`model_config`** = `ConfigDict(json_encoders={datetime: _serialize_datetime})`

## class `ConversationsResponse(BaseModel)`

- **`conversations`** = `List[ConversationItem]`

## class `SearchConversationsResponse(BaseModel)`

- **`conversations`** = `List[ConversationItem]`
- **`total_pages`** = `int`
- **`current_page`** = `int`
- **`per_page`** = `int`

## class `TaskItem(BaseModel)`

Task (action item) model for API responses

- **`id`** = `str`
- **`description`** = `str`
- **`completed`** = `bool`
- **`created_at`** = `Optional[datetime]`
- **`updated_at`** = `Optional[datetime]`
- **`due_at`** = `Optional[datetime]`
- **`completed_at`** = `Optional[datetime]`
- **`conversation_id`** = `Optional[str]`
- **`model_config`** = `ConfigDict(json_encoders={datetime: _serialize_datetime})`

## class `TasksResponse(BaseModel)`

- **`tasks`** = `List[TaskItem]`

## Internal functions

### `_serialize_datetime(value: datetime) -> str`
