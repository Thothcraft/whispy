# `routers.developer_segments_models`

<small>`routers/developer_segments_models.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/developer_segments_models.py)</small>

Wire models for L5 from-segments ingestion (re-exported by developer.py).

**`_CLIENT_SESSION_ID_ALIAS_KEYS`** = `('client_session_id', 'client_conversation_id', 'session_id', 'client_id')`


## class `DevTranscriptSegment(BaseModel)`

- **`stt_provider`** = `Optional[str]`
- **`model_config`** = `ConfigDict(title='CreateConversationTranscriptSegment')`
- **`text`** = `str`
- **`speaker`** = `Optional[str]`
- **`speaker_id`** = `Optional[int]`
- **`is_user`** = `bool`
- **`person_id`** = `Optional[str]`
- **`start`** = `float`
- **`end`** = `float`

## class `CaptureEvidenceLineageUnit(BaseModel)`

- **`id`** = `str`
- **`start_ms`** = `int`
- **`end_ms`** = `int`

## class `CaptureEvidenceLineage(BaseModel)`

- **`version`** = `Literal[1]`
- **`capability`** = `Literal['stable_artifact']`
- **`capture_root`** = `str`
- **`clock_domain`** = `Literal['desktop_session_ms']`
- **`lineage`** = `Literal['complete', 'incomplete']`
- **`units`** = `List[CaptureEvidenceLineageUnit]`

## class `CreateConversationFromTranscriptRequest(developer_segments.ContinuationFields)`

- **`model_config`** = `ConfigDict(title='CreateConversationFromTranscriptRequest')`
- **`transcript_segments`** = `List[DevTranscriptSegment]`
- **`client_processing`** = `Optional[Any]`
- **`capture_evidence`** = `Optional[CaptureEvidenceLineage]`
- **`client_session_id`** = `Optional[str]`
- **`source`** = `Optional[ConversationSource]`
- **`started_at`** = `Optional[datetime]`
- **`finished_at`** = `Optional[datetime]`
- **`language`** = `Optional[str]`
- **`geolocation`** = `Optional[GeolocationInput]`
- **`client_device_id`** = `Optional[str]`
- **`client_platform`** = `Optional[str]`
- **`conversation_role`** = `Literal['ambient', 'meeting']`
- **`folder_id`** = `Optional[str]`
- **`calendar_meeting_context`** = `Optional[DevCalendarMeetingContext]`
- **`conversation_finalization_reason`** = `Optional[str]`
- **`_sent_blank_client_session_id`** = `bool`

### `sent_blank_client_session_id(self) -> bool`

`@property`

### `blank_client_session_id_is_absent(cls, value: Any) -> Any`

`@field_validator('client_session_id', mode='before')` `@classmethod`

Treat a blank client_session_id as if it were not sent.

This field is optional metadata: the id only exists so retries dedupe,
and every caller already handles its absence. Rejecting the request on
a blank value strands the only copy of a transcript — clients that
persist a blank id retry the identical bytes forever (measured
2026-10: ~16k 422s/day against this validator, stuck sessions from
builds that stored empty client ids). Running before the length
constraints also keeps `min_length=1` in the published schema honest
for ids that carry content.

### `normalize_client_session_id(cls, value: Optional[str]) -> Optional[str]`

`@field_validator('client_session_id')` `@classmethod`

### `require_timezone_offset(cls, value: Optional[datetime]) -> Optional[datetime]`

`@field_validator('started_at', 'finished_at')` `@classmethod`

Reject offset-naive timestamps with a 422 instead of a 500.

A naive ``finished_at`` against the tz-aware ``started_at`` default (or
the reverse) makes the handler's ``finished_at <= started_at`` check
raise TypeError — an uncaught 500 on a malformed body. Both from-segments
routes (developer and first-party) share this model, so both get the 422.

**Internal methods**

### `_remember_sent_blank_client_session_id(cls, values: Any, handler: Callable[[Any], 'CreateConversationFromTranscriptRequest']) -> 'CreateConversationFromTranscriptRequest'`

`@model_validator(mode='wrap')` `@classmethod`
