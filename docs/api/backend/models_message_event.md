# `models.message_event`

<small>`models/message_event.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/message_event.py)</small>

**`FREEMIUM_ACTION_SETUP_ON_DEVICE_STT`** = `'setup_on_device_stt'`

**`FREEMIUM_ACTION_NONE`** = `'none'`


## class `MessageEvent(BaseModel)`

- **`event_type`** = `str`

### `to_json(self)`

## class `AudioCustodyEvent(MessageEvent)`

Audio-only immutable custody, independent of transcript coverage.

An absent/unknown source mapping never authorizes release of a device WAL.

- **`capture_root`** = `str`
- **`channel`** = `str`
- **`frames`** = `List[dict]`
- **`receipt`** = `dict`

## class `ConversationEvent(MessageEvent)`

- **`memory`** = `Conversation`
- **`messages`** = `Optional[List[Message]]`
- **`recording_session_id`** = `Optional[str]`
- **`conversation_id`** = `Optional[str]`
- **`lifecycle_version`** = `Optional[int]`
- **`lifecycle_phase`** = `Optional[str]`
- **`lifecycle_sequence`** = `Optional[int]`

### `to_json(self)`

## class `NewConversationCreated(MessageEvent)`

- **`processing_memory_id`** = `Optional[str]`
- **`memory_id`** = `Optional[str]`
- **`message_ids`** = `Optional[List[str]]`
- **`memory`** = `Conversation`
- **`messages`** = `Optional[List[Message]]`

### `to_json(self)`

## class `NewProcessingConversationCreated(MessageEvent)`

- **`processing_memory_id`** = `Optional[str]`
- **`memory_id`** = `Optional[str]`

### `to_json(self)`

## class `ProcessingConversationStatusChanged(MessageEvent)`

- **`processing_memory_id`** = `Optional[str]`
- **`processing_memory_status`** = `Optional[str]`
- **`memory_id`** = `Optional[str]`

### `to_json(self)`

## class `MemoryBackwardSycnedEvent(MessageEvent)`

- **`name`** = `Optional[str]`

### `to_json(self)`

## class `MessageServiceStatusEvent(MessageEvent)`

- **`event_type`** = `str`
- **`status`** = `str`
- **`status_text`** = `Optional[str]`
- **`outcome`** = `Optional[str]`
- **`provider`** = `Optional[str]`
- **`retryable`** = `Optional[bool]`
- **`reason`** = `Optional[str]`
- **`retry_after`** = `Optional[int]`
- **`mobile_standard_batch`** = `Optional[bool]`
- **`server_batch_only`** = `Optional[bool]`
- **`local_preview`** = `Optional[bool]`
- **`end_silence_seconds`** = `Optional[int]`

### `to_json(self)`

## class `ConversationSessionEvent(MessageEvent)`

- **`event_type`** = `str`
- **`conversation_id`** = `str`
- **`status`** = `str`
- **`recording_session_id`** = `Optional[str]`
- **`lifecycle_version`** = `Optional[int]`
- **`lifecycle_phase`** = `Optional[str]`
- **`lifecycle_sequence`** = `Optional[int]`

### `to_json(self)`

## class `PingEvent(MessageEvent)`

- **`event_type`** = `str`

### `to_json(self)`

## class `LastConversationEvent(MessageEvent)`

- **`event_type`** = `str`
- **`memory_id`** = `str`

### `to_json(self)`

## class `TranslationEvent(MessageEvent)`

- **`event_type`** = `str`
- **`segments`** = `List[dict[str, Any]]`

### `to_json(self)`

## class `PhotoProcessingEvent(MessageEvent)`

- **`event_type`** = `str`
- **`temp_id`** = `str`
- **`photo_id`** = `str`

### `to_json(self)`

## class `PhotoDescribedEvent(MessageEvent)`

- **`event_type`** = `str`
- **`photo_id`** = `str`
- **`description`** = `str`
- **`discarded`** = `bool`

### `to_json(self)`

## class `SpeakerLabelSuggestionEvent(MessageEvent)`

- **`event_type`** = `str`
- **`speaker_id`** = `int`
- **`person_id`** = `str`
- **`person_name`** = `str`
- **`segment_id`** = `str`
- **`is_user`** = `bool`
- **`suggested_person_id`** = `Optional[str]`
- **`retracted`** = `bool`

### `to_json(self)`

## class `SttCapLiveHeldEvent(MessageEvent)`

Session-scoped UI receipt. Seconds count only durably held live PCM.

- **`event_type`** = `str`
- **`session_id`** = `str`
- **`held_seconds`** = `int`
- **`paused`** = `bool`
- **`reset_at`** = `int`

### `to_json(self)`

## class `FreemiumThresholdReachedEvent(MessageEvent)`

- **`event_type`** = `str`
- **`remaining_seconds`** = `int`
- **`action`** = `str`

### `to_json(self)`

## class `SegmentsDeletedEvent(MessageEvent)`

- **`event_type`** = `str`
- **`segment_ids`** = `List[str]`

### `to_json(self)`

## class `ProactiveMessageEvent(MessageEvent)`

- **`event_type`** = `str`
- **`app_id`** = `str`
- **`title`** = `str`
- **`message`** = `str`
- **`conversation_id`** = `Optional[str]`

### `to_json(self)`

## class `ProactivityV2Event(MessageEvent)`

Identity-only wakeup; clients fetch authenticated feed content.

- **`event_type`** = `str`
- **`item_id`** = `str`
- **`target_kind`** = `str`
- **`target_id`** = `str`

### `to_json(self)`
