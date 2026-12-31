# `models.chat`

<small>`models/chat.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/chat.py)</small>

## class `MessageSender(str, Enum)`

- **`ai`** = `'ai'`
- **`human`** = `'human'`

## class `MessageType(str, Enum)`

- **`text`** = `'text'`
- **`day_summary`** = `'day_summary'`

## class `MessageConversationStructured(BaseModel)`

- **`title`** = `str`
- **`emoji`** = `str`

## class `MessageConversation(BaseModel)`

- **`id`** = `str`
- **`structured`** = `MessageConversationStructured`
- **`created_at`** = `datetime`

### `safe_build_many(cls, items, on_error = None) -> list['MessageConversation']`

`@classmethod`

Build members without raising on a malformed item.

Chat callers hand in memory docs as dicts, partially-filled documents,
or live pydantic objects, and run this AFTER the chat message is already
persisted — a throw there orphans the persisted id while a fresh
in-memory id desyncs the client. Bad members skip; ``on_error(member,
exc)`` is invoked per skip so drops stay visible in logs.

## class `ChatFileVideo(BaseModel)`

A video attachment stored as stills (utils.media.video_frames); the clip itself is not kept.

The FileChat's own file is the overview contact sheet. The filmstrip holds every sampled
frame for closer looks at a time window. ``transcript`` is encrypted at rest like chat text.

- **`duration_seconds`** = `float`
- **`frame_times`** = `List[float]`
- **`strip_file_id`** = `str`
- **`strip_times`** = `List[float]`
- **`strip_columns`** = `int`
- **`strip_cell_width`** = `int`
- **`strip_cell_height`** = `int`
- **`transcript`** = `str`

## class `FileChat(BaseModel)`

- **`id`** = `str`
- **`name`** = `str`
- **`thumbnail`** = `Optional[str]`
- **`mime_type`** = `str`
- **`openai_file_id`** = `str`
- **`created_at`** = `datetime`
- **`thumb_name`** = `Optional[str]`
- **`video`** = `Optional[ChatFileVideo]`

### `is_image(self)`

### `is_document(self) -> bool`

### `model_dump(self, **kwargs)`

### `client_dump(self) -> Dict[str, Any]`

Upload response: clients get the video length, never the transcript or filmstrip ids.

## class `ChartDataPoint(BaseModel)`

- **`label`** = `str`
- **`value`** = `float`

## class `ChartDataset(BaseModel)`

- **`label`** = `str`
- **`data_points`** = `List[ChartDataPoint]`
- **`color`** = `Optional[str]`

## class `ChartData(BaseModel)`

- **`chart_type`** = `Literal['line', 'bar']`
- **`title`** = `str`
- **`x_label`** = `Optional[str]`
- **`y_label`** = `Optional[str]`
- **`datasets`** = `List[ChartDataset]`

## class `ChatEvidenceReference(BaseModel)`

One bounded, optional source reference attached to a chat answer.

The answer text remains authoritative.  Clients may render these references
as supplemental chrome, but an unavailable or future reference must never
make the answer itself unreadable.

- **`id`** = `str`
- **`kind`** = `str`
- **`state`** = `str`
- **`title`** = `Optional[str]`
- **`summary`** = `Optional[str]`
- **`conversation_id`** = `Optional[str]`
- **`segment_id`** = `Optional[str]`
- **`frame_id`** = `Optional[str]`
- **`request_id`** = `Optional[str]`
- **`start_ms`** = `Optional[int]`
- **`end_ms`** = `Optional[int]`
- **`captured_at_ms`** = `Optional[int]`
- **`error_code`** = `Optional[str]`
- **`error_message`** = `Optional[str]`
- **`metadata`** = `Dict[str, Any]`

**Internal methods**

### `_normalize_evidence_id(cls, value: str) -> str`

`@field_validator('id')` `@classmethod`

### `_normalize_evidence_kind(cls, value: str) -> str`

`@field_validator('kind')` `@classmethod`

### `_normalize_evidence_state(cls, value: str) -> str`

`@field_validator('state')` `@classmethod`

### `_strip_evidence_strings(cls, value: Optional[str]) -> Optional[str]`

`@field_validator('title', 'summary', 'conversation_id', 'segment_id', 'frame_id', 'request_id', 'error_code', 'error_message')` `@classmethod`

### `_validate_evidence_identity(self) -> 'ChatEvidenceReference'`

`@model_validator(mode='after')`

## class `ChatEvidenceEnvelope(BaseModel)`

Versioned transport envelope for supplemental chat evidence.

- **`schema_version`** = `int`
- **`request_id`** = `Optional[str]`
- **`references`** = `List[ChatEvidenceReference]`

**Internal methods**

### `_strip_request_id(cls, value: Optional[str]) -> Optional[str]`

`@field_validator('request_id')` `@classmethod`

### `_reject_duplicate_reference_ids(self) -> 'ChatEvidenceEnvelope'`

`@model_validator(mode='after')`

## class `EditReceiptBlock(BaseModel)`

Server-authored write receipt. IDs and URLs never encode item content.

- **`type`** = `Literal['editReceipt']`
- **`id`** = `str`
- **`receiptId`** = `str`
- **`targetKind`** = `Literal['conversation', 'memory', 'task', 'person']`
- **`action`** = `Literal['created', 'updated', 'deleted', 'completed', 'uncompleted', 'renamed']`
- **`targetId`** = `str`
- **`summary`** = `str`
- **`undoable`** = `bool`
- **`undoneAt`** = `Optional[datetime]`

## class `UndoChatReceiptResponse(BaseModel)`

- **`status`** = `Literal['undone', 'already_undone', 'unavailable']`
- **`block`** = `EditReceiptBlock`

## class `Message(BaseModel)`

- **`id`** = `str`
- **`text`** = `str`
- **`created_at`** = `datetime`
- **`sender`** = `MessageSender`
- **`app_id`** = `Optional[str]`
- **`plugin_id`** = `Optional[str]`
- **`from_external_integration`** = `bool`
- **`type`** = `MessageType`
- **`memories_id`** = `List[str]`
- **`memories`** = `List[MessageConversation]`
- **`reported`** = `bool`
- **`report_reason`** = `Optional[str]`
- **`files_id`** = `List[str]`
- **`files`** = `List[FileChat]`
- **`chat_session_id`** = `Optional[str]`
- **`session_id`** = `Optional[str]`
- **`data_protection_level`** = `Optional[str]`
- **`langsmith_run_id`** = `Optional[str]`
- **`prompt_name`** = `Optional[str]`
- **`prompt_commit`** = `Optional[str]`
- **`rating`** = `Optional[int]`
- **`metadata`** = `Optional[str]`
- **`content_blocks`** = `List[dict[str, Any]]`
- **`evidence`** = `Optional[ChatEvidenceEnvelope]`
- **`client_message_id`** = `Optional[str]`
- **`message_source`** = `Optional[str]`
- **`journal_revision`** = `Optional[int]`
- **`chart_data`** = `Optional[Union[ChartData, dict]]`

### `deserialize_many_safe(cls, records, on_error = None) -> List['Message']`

`@classmethod`

Build Message objects from raw stored records, skipping any that fail
validation so one malformed or legacy chat message cannot 500 a whole history
load. on_error(record, exception), when provided, is called for each skip.

### `get_messages_as_string(messages: List['Message'], use_user_name_if_available: bool = False, use_plugin_name_if_available: bool = False, include_file_info: bool = False, app_name_resolver: Optional[AppNameResolver] = None) -> str`

`@staticmethod`

### `get_messages_as_xml(messages: List['Message'], use_user_name_if_available: bool = False, use_plugin_name_if_available: bool = False, include_file_info: bool = False, app_name_resolver: Optional[AppNameResolver] = None) -> str`

`@staticmethod`

**Internal methods**

### `_sync_app_and_plugin_ids(cls, data: Any) -> Any`

`@model_validator(mode='before')` `@classmethod`

### `_resolve_sender_name(message: 'Message', *, use_plugin_name_if_available: bool, app_name_by_id: Dict[str, Optional[str]], app_name_resolver: Optional[AppNameResolver]) -> str`

`@staticmethod`

## class `ResponseMessage(Message)`

- **`ask_for_nps`** = `Optional[bool]`

## class `PageContext(BaseModel)`

Page context for chat - indicates what the user is currently viewing.

When ``type`` is ``conversation`` with an ``id``, and/or ``start_date`` /
``end_date`` are set, retrieval tools hard-scope to that conversation and/or
timeframe (#4515). Dates must include a timezone offset
(YYYY-MM-DDTHH:MM:SS+HH:MM).

- **`type`** = `Literal['conversation', 'task', 'memory', 'recap']`
- **`id`** = `Optional[str]`
- **`title`** = `Optional[str]`
- **`start_date`** = `Optional[str]`
- **`end_date`** = `Optional[str]`

**Internal methods**

### `_require_aware_iso(value: str, field_name: str) -> Optional[str]`

`@staticmethod`

### `_validate_scope_dates(cls, value: Any, info: ValidationInfo) -> Optional[str]`

`@field_validator('start_date', 'end_date', mode='before')` `@classmethod`

## class `SendMessageRequest(BaseModel)`

- **`text`** = `str`
- **`file_ids`** = `Optional[List[str]]`
- **`context`** = `Optional[PageContext]`
- **`time_zone`** = `Optional[str]`
- **`device_tools`** = `Optional[List[str]]`

**Internal methods**

### `_validate_time_zone(cls, value: Any) -> Optional[str]`

`@field_validator('time_zone', mode='before')` `@classmethod`

## class `DeviceToolResultRequest(BaseModel)`

A client's result for one in-flight device tool call.

- **`result`** = `Dict[str, Any]`

## class `DeviceToolResultResponse(BaseModel)`

Acknowledgement that a device tool result was handed over.

- **`status`** = `str`

## class `GenerateReplyTurn(BaseModel)`

A prior turn supplied by the caller purely as generation context.

- **`text`** = `str`
- **`sender`** = `MessageSender`

## class `GenerateReplyRequest(BaseModel)`

- **`text`** = `str`
- **`history`** = `List[GenerateReplyTurn]`
- **`app_id`** = `Optional[str]`

## class `GenerateReplyResponse(BaseModel)`

- **`text`** = `str`
- **`app_id`** = `Optional[str]`

## class `RateMessageRequest(BaseModel)`

- **`rating`** = `Optional[int]`
- **`reason`** = `Optional[FeedbackReason]`
- **`comment`** = `Optional[str]`

## class `ShareChatMessagesRequest(BaseModel)`

- **`message_ids`** = `list[str]`

## class `ChatSession(BaseModel)`

- **`id`** = `str`
- **`message_ids`** = `Optional[List[str]]`
- **`file_ids`** = `Optional[List[str]]`
- **`app_id`** = `Optional[str]`
- **`plugin_id`** = `Optional[str]`
- **`created_at`** = `datetime`
- **`openai_thread_id`** = `Optional[str]`
- **`openai_assistant_id`** = `Optional[str]`

### `add_file_ids(self, new_file_ids: List[str])`

### `retrieve_new_file(self, file_ids) -> List`

**Internal methods**

### `_sync_chat_session_app_and_plugin_ids(cls, data: Any) -> Any`

`@model_validator(mode='before')` `@classmethod`

## Functions

### `chat_file_is_document(name: str, mime_type: Optional[str]) -> bool`

True for any OpenAI-allowlisted chat document type, including PDF.

Images are not in this allowlist. Extension is checked first and wins when
present; MIME is the fallback so a missing MIME neither admits nor rejects
on its own.

## Internal functions

### `_chat_file_normalized_mime(mime_type: Optional[str]) -> str`

Lowercase MIME, treating missing values and str(None)=='None' as empty.
