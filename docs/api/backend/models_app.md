# `models.app`

<small>`models/app.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/app.py)</small>

**`APP_REDUCE_EXCLUDE_FIELDS`** = `{'reviews', 'user_review', 'persona_prompt', 'chat_prompt', 'memory_prompt', 'payment_product_id', 'payment_price_id', '`


## class `AppReview(BaseModel)`

- **`uid`** = `str`
- **`rated_at`** = `datetime`
- **`score`** = `float`
- **`review`** = `str`
- **`username`** = `Optional[str]`
- **`response`** = `Optional[str]`
- **`responded_at`** = `Optional[datetime]`

### `from_json(cls, json_data: Mapping[str, Any]) -> 'AppReview'`

`@classmethod`

## class `AuthStep(BaseModel)`

- **`name`** = `str`
- **`url`** = `str`

## class `ActionType(str, Enum)`

- **`CREATE_MEMORY`** = `'create_conversation'`
- **`CREATE_FACTS`** = `'create_facts'`
- **`READ_MEMORIES`** = `'read_memories'`
- **`READ_CONVERSATIONS`** = `'read_conversations'`
- **`READ_TASKS`** = `'read_tasks'`

## class `Action(BaseModel)`

- **`action`** = `ActionType`

## class `ExternalIntegration(BaseModel)`

- **`triggers_on`** = `Optional[str]`
- **`webhook_url`** = `Optional[str]`
- **`setup_completed_url`** = `Optional[str]`
- **`setup_instructions_file_path`** = `Optional[str]`
- **`is_instructions_url`** = `bool`
- **`auth_steps`** = `Optional[List[AuthStep]]`
- **`app_home_url`** = `Optional[str]`
- **`actions`** = `Optional[List[Action]]`
- **`chat_tools_manifest_url`** = `Optional[str]`
- **`chat_messages_enabled`** = `bool`
- **`chat_messages_target`** = `Literal['main', 'app']`
- **`chat_messages_notify`** = `bool`
- **`mcp_server_url`** = `Optional[str]`
- **`mcp_oauth_tokens`** = `Optional[dict[str, Any]]`

## class `ProactiveNotification(BaseModel)`

- **`scopes`** = `Set[str]`

## class `ChatTool(BaseModel)`

Definition of a tool that an app provides for chat

- **`name`** = `str`
- **`description`** = `str`
- **`endpoint`** = `str`
- **`method`** = `str`
- **`parameters`** = `Optional[dict[str, Any]]`
- **`auth_required`** = `bool`
- **`status_message`** = `Optional[str]`
- **`is_mcp`** = `bool`
- **`transport`** = `str`

### `deserialize_parameters(cls, v: Any) -> Any`

`@field_validator('parameters', mode='before')` `@classmethod`

Deserialize parameters from JSON string (stored that way in Firestore to avoid nesting limits).

## class `ApiKey(BaseModel)`

- **`id`** = `str`
- **`hashed`** = `str`
- **`label`** = `str`
- **`created_at`** = `Optional[datetime]`

## class `AppBaseModel(BaseModel)`

Base App model for list views - contains common fields only.

- **`id`** = `str`
- **`name`** = `str`
- **`uid`** = `Optional[str]`
- **`private`** = `bool`
- **`approved`** = `bool`
- **`status`** = `str`
- **`category`** = `str`
- **`author`** = `str`
- **`description`** = `str`
- **`image`** = `str`
- **`capabilities`** = `Set[str]`
- **`username`** = `Optional[str]`
- **`connected_accounts`** = `List[str]`
- **`external_integration`** = `Optional[ExternalIntegration]`
- **`rating_avg`** = `Optional[float]`
- **`rating_count`** = `int`
- **`enabled`** = `bool`
- **`trigger_workflow_memories`** = `bool`
- **`installs`** = `int`
- **`score`** = `Optional[float]`
- **`proactive_notification`** = `Optional[ProactiveNotification]`
- **`created_at`** = `Optional[datetime]`
- **`is_paid`** = `Optional[bool]`
- **`price`** = `Optional[float]`
- **`payment_plan`** = `Optional[str]`
- **`payment_link`** = `Optional[str]`
- **`is_user_paid`** = `Optional[bool]`
- **`thumbnails`** = `Optional[List[str]]`
- **`thumbnail_urls`** = `Optional[List[str]]`
- **`is_influencer`** = `Optional[bool]`
- **`is_popular`** = `Optional[bool]`
- **`official`** = `Optional[bool]`
- **`chat_tools`** = `Optional[List[ChatTool]]`
- **`source_code_url`** = `Optional[str]`
- **`disabled`** = `Optional[bool]`
- **`disabled_reason`** = `Optional[str]`
- **`disabled_at`** = `Optional[str]`
- **`disabled_error`** = `Optional[str]`

## class `AppCatalogItem(BaseModel)`

Desktop app catalog response item for list/search views.

- **`id`** = `str`
- **`name`** = `str`
- **`description`** = `str`
- **`image`** = `str`
- **`category`** = `str`
- **`author`** = `str`
- **`capabilities`** = `List[str]`
- **`approved`** = `bool`
- **`status`** = `str`
- **`private`** = `bool`
- **`installs`** = `int`
- **`rating_avg`** = `Optional[float]`
- **`rating_count`** = `int`
- **`external_integration`** = `Optional[ExternalIntegration]`
- **`is_paid`** = `Optional[bool]`
- **`price`** = `Optional[float]`
- **`enabled`** = `bool`

## class `App(AppBaseModel)`

Full App model - includes large/internal fields for detail views.

- **`email`** = `Optional[str]`
- **`memory_prompt`** = `Optional[str]`
- **`chat_prompt`** = `Optional[str]`
- **`persona_prompt`** = `Optional[str]`
- **`twitter`** = `Optional[dict[str, Any]]`
- **`reviews`** = `List[AppReview]`
- **`user_review`** = `Optional[AppReview]`
- **`money_made`** = `Optional[float]`
- **`usage_count`** = `Optional[int]`
- **`payment_product_id`** = `Optional[str]`
- **`payment_price_id`** = `Optional[str]`
- **`payment_link_id`** = `Optional[str]`

### `get_rating_avg(self) -> Optional[str]`

### `has_capability(self, capability: str) -> bool`

### `works_with_memories(self) -> bool`

### `works_with_chat(self) -> bool`

### `is_a_persona(self) -> bool`

### `works_externally(self) -> bool`

### `triggers_on_conversation_creation(self) -> bool`

### `triggers_realtime(self) -> bool`

### `triggers_realtime_audio_bytes(self) -> bool`

### `filter_proactive_notification_scopes(self, params: List[str]) -> List[str]`

### `get_image_url(self) -> str`

### `has_chat_tools(self) -> bool`

Check if app provides chat tools

### `to_reduced_dict(self) -> dict[str, Any]`

Serialize for list views with reduced fields.

Excludes large/redundant fields that are not needed in app list displays.
Uses APP_REDUCE_EXCLUDE_FIELDS constant for consistency with cache reduction.

### `reduce_dict(app_dict: Mapping[str, Any]) -> dict[str, Any]`

`@staticmethod`

Reduce a raw app dict by excluding large/redundant fields.

Use this for reducing dicts before caching. For App instances, use to_reduced_dict().

### `deserialize_safe(cls, data: Any) -> Optional['App']`

`@classmethod`

Build an App from a raw stored record, returning None if validation fails so one
malformed or legacy document cannot crash detail views with HTTP 500.

## class `AppCreate(BaseModel)`

- **`id`** = `str`
- **`name`** = `str`
- **`uid`** = `Optional[str]`
- **`private`** = `bool`
- **`approved`** = `bool`
- **`status`** = `str`
- **`category`** = `str`
- **`email`** = `Optional[str]`
- **`author`** = `str`
- **`description`** = `str`
- **`image`** = `str`
- **`capabilities`** = `Set[str]`
- **`memory_prompt`** = `Optional[str]`
- **`chat_prompt`** = `Optional[str]`
- **`persona_prompt`** = `Optional[str]`
- **`username`** = `Optional[str]`
- **`connected_accounts`** = `List[str]`
- **`twitter`** = `Optional[dict[str, Any]]`
- **`external_integration`** = `Optional[ExternalIntegration]`
- **`proactive_notification`** = `Optional[ProactiveNotification]`
- **`created_at`** = `Optional[datetime]`
- **`is_paid`** = `Optional[bool]`
- **`price`** = `Optional[float]`
- **`payment_plan`** = `Optional[str]`
- **`thumbnails`** = `Optional[List[str]]`
- **`chat_tools`** = `Optional[List[ChatTool]]`
- **`source_code_url`** = `Optional[str]`

## class `AppUpdate(BaseModel)`

- **`id`** = `str`
- **`name`** = `Optional[str]`
- **`private`** = `Optional[bool]`
- **`category`** = `Optional[str]`
- **`email`** = `Optional[str]`
- **`author`** = `Optional[str]`
- **`description`** = `Optional[str]`
- **`image`** = `Optional[str]`
- **`capabilities`** = `Optional[Set[str]]`
- **`memory_prompt`** = `Optional[str]`
- **`chat_prompt`** = `Optional[str]`
- **`persona_prompt`** = `Optional[str]`
- **`username`** = `Optional[str]`
- **`connected_accounts`** = `Optional[List[str]]`
- **`twitter`** = `Optional[dict[str, Any]]`
- **`external_integration`** = `Optional[ExternalIntegration]`
- **`proactive_notification`** = `Optional[ProactiveNotification]`
- **`created_at`** = `Optional[datetime]`
- **`is_paid`** = `Optional[bool]`
- **`price`** = `Optional[float]`
- **`payment_plan`** = `Optional[str]`
- **`thumbnails`** = `Optional[List[str]]`
- **`chat_tools`** = `Optional[List[ChatTool]]`
- **`updated_at`** = `Optional[datetime]`
- **`source_code_url`** = `Optional[str]`
- **`disabled`** = `Optional[bool]`
- **`disabled_reason`** = `Optional[str]`

## class `UsageHistoryType(str, Enum)`

- **`memory_created_external_integration`** = `'memory_created_external_integration'`
- **`transcript_processed_external_integration`** = `'transcript_processed_external_integration'`
- **`memory_created_prompt`** = `'memory_created_prompt'`
- **`chat_message_sent`** = `'chat_message_sent'`

## class `UsageHistoryItem(BaseModel)`

- **`uid`** = `str`
- **`memory_id`** = `Optional[str]`
- **`timestamp`** = `datetime`
- **`type`** = `UsageHistoryType`
