# `models.other`

<small>`models/other.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/other.py)</small>

## class `SaveFcmTokenRequest(BaseModel)`

- **`fcm_token`** = `str`
- **`time_zone`** = `str`
- **`registration_order`** = `int | None`

### `validate_timezone(cls, value: str) -> str`

`@field_validator('time_zone')` `@classmethod`

## class `SyncUserTimeZoneRequest(BaseModel)`

- **`time_zone`** = `str`

### `validate_timezone(cls, value: str) -> str`

`@field_validator('time_zone')` `@classmethod`

## class `FcmTokenResponse(BaseModel)`

- **`status`** = `str`

## class `SendNotificationRequest(BaseModel)`

- **`uid`** = `str`
- **`title`** = `str`
- **`body`** = `str`
- **`data`** = `dict`

## class `SendAppNotificationRequest(BaseModel)`

- **`aid`** = `str`
- **`message`** = `str`
- **`uid`** = `str`

## class `UploadProfile(BaseModel)`

- **`bytes`** = `List[List[int]]`
- **`duration`** = `int`

## class `CreatePerson(BaseModel)`

- **`name`** = `str`

## class `VoiceReadiness(str, Enum)`

- **`ready`** = `'ready'`
- **`saved_sample_awaiting_embedding`** = `'saved_sample_awaiting_embedding'`
- **`not_learned`** = `'not_learned'`
- **`unknown`** = `'unknown'`

## class `PersonConfidence(str, Enum)`

How sure Omi is about this person's voice, from the user's own answers.

- **`unknown`** = `'unknown'`
- **`confirmed`** = `'confirmed'`
- **`likely`** = `'likely'`
- **`unverified`** = `'unverified'`

## class `PersonConfidenceReason(BaseModel)`

- **`code`** = `str`
- **`count`** = `int`

## class `Person(BaseModel)`

- **`id`** = `str`
- **`name`** = `str`
- **`created_at`** = `Optional[datetime]`
- **`updated_at`** = `Optional[datetime]`
- **`speech_samples`** = `List[str]`
- **`speech_sample_transcripts`** = `Optional[List[str]]`
- **`speech_samples_version`** = `int`
- **`voice_readiness`** = `VoiceReadiness`
- **`voice_learning_state`** = `Literal['learned', 'pending', 'needs_more_speech', 'disabled', 'unknown']`
- **`voice_speech_seconds`** = `Optional[float]`
- **`voice_needed_seconds`** = `Optional[float]`
- **`pinned`** = `bool`
- **`pinned_at`** = `Optional[datetime]`
- **`confidence`** = `PersonConfidence`
- **`confidence_reasons`** = `List[PersonConfidenceReason]`
- **`labels_to_confirm`** = `Optional[int]`
- **`last_labeled_at`** = `Optional[datetime]`
- **`conversation_count`** = `Optional[int]`
- **`last_heard_at`** = `Optional[datetime]`
- **`talk_seconds`** = `Optional[float]`
- **`auto_conversation_count`** = `Optional[int]`
- **`label_evidence`** = `SkipJsonSchema[Optional[dict]]`

### `derive_voice_readiness(cls, data)`

`@model_validator(mode='before')` `@classmethod`

### `refresh_confidence(self) -> None`

Recompute after stats arrive; stats add reasons but never move the band.

### `deserialize_many_safe(cls, records: Iterable[Mapping[str, Any]], on_error: Optional[Callable[[Mapping[str, Any], Exception], None]] = None) -> List['Person']`

`@classmethod`

Build Person objects from raw stored records, skipping any that fail validation so one
malformed or legacy person document cannot break a whole people lookup. on_error(record,
exception), when provided, is called for each skip. Mirrors Message.deserialize_many_safe.

## Functions

### `voice_readiness(data: Mapping[str, Any]) -> VoiceReadiness`

Report stored recognition evidence, never infer a queued enrollment job.

### `confidence_fields(evidence: Any, readiness: Any, *, conversation_count: Optional[int] = None, auto_conversation_count: Optional[int] = None) -> dict`
