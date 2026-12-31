# `models.conversation`

<small>`models/conversation.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/conversation.py)</small>

**`_EMAIL_RE`** = `re.compile('[^\\s@]+@[^\\s@]+\\.[^\\s@]+')`


## class `UpdateConversation(BaseModel)`

- **`title`** = `Optional[str]`
- **`overview`** = `Optional[str]`

## class `SharedConversationChatHistoryMessage(BaseModel)`

- **`model_config`** = `{'extra': 'forbid'}`
- **`role`** = `Literal['user', 'assistant']`
- **`content`** = `str`

### `validate_content(cls, value: str) -> str`

`@field_validator('content')` `@classmethod`

## class `SharedConversationChatRequest(BaseModel)`

- **`model_config`** = `{'extra': 'forbid'}`
- **`conversation_id`** = `str`
- **`question`** = `str`
- **`history`** = `List[SharedConversationChatHistoryMessage]`

### `validate_non_blank_text(cls, value: str) -> str`

`@field_validator('conversation_id', 'question')` `@classmethod`

## class `SharedConversationChatResponse(BaseModel)`

- **`model_config`** = `{'extra': 'forbid'}`
- **`message`** = `str`
- **`remaining_free_questions`** = `int | None`

## class `SharedActionItem(BaseModel)`

Public share projection of an action item.

- **`model_config`** = `{'extra': 'ignore'}`
- **`description`** = `str`
- **`completed`** = `bool`
- **`owner_name`** = `Optional[str]`
- **`due_at`** = `Optional[datetime]`
- **`due_certainty`** = `Optional[Literal['confirmed', 'tentative']]`
- **`context`** = `Optional[str]`

### `drop_email_shaped_owner(cls, value)`

`@field_validator('owner_name', mode='before')` `@classmethod`

## class `SharedSection(BaseModel)`

Public note content linked to the transcript segments on the same share payload.

- **`model_config`** = `{'extra': 'ignore'}`
- **`heading`** = `str`
- **`body_markdown`** = `str`
- **`kind`** = `Literal['main', 'side_notes']`
- **`source_segment_ids`** = `List[str]`

## class `SharedEvent(BaseModel)`

Public share projection of a structured event.

- **`model_config`** = `{'extra': 'ignore'}`
- **`title`** = `str`
- **`description`** = `str`
- **`start`** = `datetime`
- **`duration`** = `int`
- **`created`** = `bool`

## class `SharedParticipant(BaseModel)`

Public share projection of a meeting participant — never an email.

- **`model_config`** = `{'extra': 'ignore'}`
- **`name`** = `Optional[str]`
- **`organization`** = `Optional[str]`
- **`role`** = `Optional[str]`
- **`is_ai_agent`** = `bool`
- **`source`** = `Optional[Literal['roster', 'transcript']]`

## class `SharedStructured(BaseModel)`

Public share projection of conversation structure.

- **`model_config`** = `{'extra': 'ignore'}`
- **`title`** = `str`
- **`overview`** = `str`
- **`emoji`** = `str`
- **`category`** = `CategoryEnum`
- **`sections`** = `List[SharedSection]`
- **`action_items`** = `List[SharedActionItem]`
- **`events`** = `List[SharedEvent]`
- **`meeting_type`** = `Optional[MeetingType]`
- **`participants`** = `List[SharedParticipant]`

### `drop_unidentifiable_participants(cls, value)`

`@field_validator('participants', mode='before')` `@classmethod`

**Internal methods**

### `_omit_unset_rich_fields(self, handler)`

`@model_serializer(mode='wrap')`

## class `SharedTranscriptSegment(BaseModel)`

Public share projection of a transcript turn.

- **`model_config`** = `{'extra': 'ignore'}`
- **`id`** = `Optional[str]`
- **`text`** = `str`
- **`original_text`** = `Optional[str]`
- **`speaker`** = `Optional[str]`
- **`speaker_id`** = `Optional[int]`
- **`is_user`** = `bool`
- **`person_id`** = `Optional[str]`
- **`start`** = `float`
- **`end`** = `float`

### `omit_absent_original(self, handler)`

`@model_serializer(mode='wrap')`

## class `SharedAppResult(BaseModel)`

- **`model_config`** = `{'extra': 'ignore'}`
- **`app_id`** = `Optional[str]`
- **`content`** = `str`

## class `SharedPluginResult(BaseModel)`

- **`model_config`** = `{'extra': 'ignore'}`
- **`plugin_id`** = `Optional[str]`
- **`content`** = `str`

## class `SharedPerson(BaseModel)`

Speaker-label projection for a shared conversation.

- **`model_config`** = `{'extra': 'ignore'}`
- **`id`** = `str`
- **`name`** = `str`

## class `SharedConversationResponse(BaseModel)`

Public unauthenticated shared-conversation payload. Only declared fields are returned.

- **`model_config`** = `{'extra': 'ignore'}`
- **`id`** = `str`
- **`created_at`** = `datetime`
- **`started_at`** = `Optional[datetime]`
- **`finished_at`** = `Optional[datetime]`
- **`language`** = `Optional[str]`
- **`source`** = `Optional[ConversationSource]`
- **`status`** = `Optional[ConversationStatus]`
- **`visibility`** = `ConversationVisibility`
- **`structured`** = `SharedStructured`
- **`transcript_segments`** = `List[SharedTranscriptSegment]`
- **`apps_results`** = `List[SharedAppResult]`
- **`plugins_results`** = `List[SharedPluginResult]`
- **`people`** = `List[SharedPerson]`

## class `PluginResult(BaseModel)`

- **`plugin_id`** = `Optional[str]`
- **`content`** = `str`

## class `AppResult(BaseModel)`

- **`app_id`** = `Optional[str]`
- **`content`** = `str`

## class `CalendarEventLink(BaseModel)`

Links a conversation to a Google Calendar event.

- **`event_id`** = `str`
- **`title`** = `str`
- **`attendees`** = `List[str]`
- **`attendee_emails`** = `List[str]`
- **`start_time`** = `datetime`
- **`end_time`** = `datetime`
- **`html_link`** = `Optional[str]`

## class `ConversationPostProcessing(BaseModel)`

- **`status`** = `PostProcessingStatus`
- **`model`** = `PostProcessingModel`
- **`fail_reason`** = `Optional[str]`

## class `ConversationAudioSpan(BaseModel)`

Maps one captured audio_file part into the dense conversation MP3.

wall_offset is seconds relative to conversation.started_at (the same basis
as TranscriptSegment.start); artifact_offset is seconds into the MP3. The
>90s inter-part gaps are collapsed in the artifact, so segment-level seek is
span arithmetic: artifact_pos = artifact_offset + (segment.start - wall_offset).

- **`file_id`** = `str`
- **`wall_offset`** = `float`
- **`artifact_offset`** = `float`
- **`len`** = `float`

## class `AudioTimelineProvenance(BaseModel)`

Audio-timeline v2 provenance marker on eligible conversation rows.

Present only on single-channel, server-STT live captures admitted under
AUDIO_TIMELINE_V2: both transcript segment offsets and audio chunk starts
are projections of one capture sample cursor anchored at the conversation's
first accepted audio sample (started_at is that origin, pinned once).
Absent on legacy, resumed-v1, multi-channel, custom-STT, sync-merged or
mixed-source rows.

- **`version`** = `int`

## class `ConversationAudio(BaseModel)`

Stamp for the conversation-level playback artifact (playback/{uid}/{conv}/conversation.mp3).

audio_files_fingerprint identifies the audio_files content the artifact was
built from; a mismatch with the doc's current audio_files means the artifact
is stale and must be rebuilt.

- **`audio_files_fingerprint`** = `str`
- **`duration`** = `float`
- **`captured_duration`** = `float`
- **`spans`** = `List[ConversationAudioSpan]`
- **`content_type`** = `str`
- **`built_at`** = `Optional[datetime]`

## class `TranscriptMatchSnippet(BaseModel)`

Grep-style transcript hit returned on conversation search for seek-to-moment UX.

- **`text`** = `str`
- **`segment_id`** = `Optional[str]`
- **`start`** = `Optional[float]`
- **`end`** = `Optional[float]`
- **`start_ms`** = `Optional[int]`
- **`end_ms`** = `Optional[int]`
- **`speaker_id`** = `Optional[int]`

## class `CaptureGroupMember(BaseModel)`

- **`id`** = `str`
- **`source`** = `Optional[str]`
- **`started_at`** = `Optional[datetime]`
- **`finished_at`** = `Optional[datetime]`

## class `CaptureGroup(BaseModel)`

Conversations from different capture surfaces that recorded one event.

Server-authored by ``database.capture_groups`` only after the captures are
shown to share speech. ``id`` is the event identity and never changes when
``primary_id`` (the longest capture) does. Clients present the group as one
row and keep every member reachable.

- **`id`** = `str`
- **`primary_id`** = `str`
- **`revision`** = `int`
- **`members`** = `List[CaptureGroupMember]`

## class `ConversationSpeakers(BaseModel)`

Server-authored meaning of this conversation's ``speaker_id`` values.

``resolved``: re-diarized from the stored audio, so each ``speaker_id`` is one
voice for the whole conversation. ``capture``: one uninterrupted capture
diarized it, so capture's ids are that diarization. ``unavailable``: capture
restarted its numbering (reconnects, failovers, uploaded chunks) and no
stored audio could resolve it, so ids are not people and must not be counted.
``participant_speaker_ids`` lists the voices that spoke enough to count as
participants; it is empty when the status is ``unavailable``.

- **`status`** = `Literal['resolved', 'capture', 'unavailable']`
- **`version`** = `int`
- **`participant_speaker_ids`** = `List[int]`
- **`input_membership_sha256`** = `SkipJsonSchema[Optional[str]]`

**Internal methods**

### `_serialize_membership(self, handler, info)`

`@model_serializer(mode='wrap')`

## class `CaptureEvidenceMetadata(BaseModel)`

Internal S1 receipt. Missing source positions are explicitly unknown.

- **`version`** = `Literal[1]`
- **`capability`** = `Literal['source_position', 'stable_artifact', 'unknown']`
- **`coverage`** = `Optional[Literal['unknown', 'incomplete', 'mapped']]`
- **`origin`** = `Optional[str]`
- **`reason`** = `Optional[str]`
- **`capture_root`** = `Optional[str]`
- **`channel`** = `Optional[str]`
- **`clock_epoch`** = `Optional[str]`
- **`source_start`** = `Optional[int]`
- **`source_end`** = `Optional[int]`
- **`runs`** = `Optional[List[Dict[str, Any]]]`
- **`receipts`** = `Optional[List[Dict[str, Any]]]`
- **`conflicts`** = `Optional[int]`
- **`proof`** = `Optional[str]`
- **`lifetime`** = `Optional[Dict[str, Any]]`

## class `RecordAudioPartial(BaseModel)`

Available transcript is incomplete; this never certifies a complete seal.

- **`version`** = `Literal[1]`
- **`reason`** = `Literal['tail_lagging', 'budget_limit', 'tail_lost_or_unproven']`
- **`generation`** = `int`
- **`applied_generation`** = `int`

## class `RecordingPiece(BaseModel)`

- **`recording_id`** = `str`
- **`audio_file_id`** = `str`
- **`start`** = `float`
- **`end`** = `float`

## class `LiveSummaryPreview(BaseModel)`

- **`structured`** = `Structured`
- **`summary_covers_through`** = `datetime`

## class `Conversation(BaseModel)`

- **`title_content_units`** = `float`
- **`notes_quality_filter_input_hash`** = `Optional[str]`
- **`notes_llm_input_hash`** = `Optional[str]`
- **`notes_llm_output_hash`** = `Optional[str]`
- **`l1_llm_input_hash`** = `Optional[str]`
- **`sync_content_revision`** = `Optional[int]`
- **`sync_relevance`** = `Optional[Literal['keep', 'review']]`
- **`id`** = `str`
- **`created_at`** = `datetime`
- **`updated_at`** = `Optional[datetime]`
- **`started_at`** = `Optional[datetime]`
- **`finished_at`** = `Optional[datetime]`
- **`capture_timezone`** = `Optional[str]`
- **`capture_time_trust`** = `Optional[Literal['untrusted']]`
- **`recorded_start`** = `Optional[datetime]`
- **`recorded_end`** = `Optional[datetime]`
- **`arrival_at`** = `Optional[datetime]`
- **`clock`** = `Optional[RecordedClock]`
- **`episode_id`** = `Optional[str]`
- **`recording`** = `Optional[bool]`
- **`kind`** = `Optional[Literal['conversation', 'voice_work', 'media', 'background']]`
- **`home_hidden`** = `Optional[bool]`
- **`home_hidden_reason`** = `Optional[str]`
- **`outline_kind`** = `SkipJsonSchema[Optional[str]]`
- **`tile_state`** = `Optional[Literal['live', 'transcribing', 'writing', 'done', 'failed']]`
- **`title_locked`** = `Optional[bool]`
- **`recording_pieces`** = `Optional[List[RecordingPiece]]`
- **`manual_end`** = `Optional[bool]`
- **`summary_covers_through`** = `Optional[datetime]`
- **`live_summary`** = `Optional[LiveSummaryPreview]`
- **`v3_pending`** = `SkipJsonSchema[Optional[bool]]`
- **`v3_derived`** = `SkipJsonSchema[Optional[bool]]`
- **`v3_recording_ids`** = `SkipJsonSchema[Optional[List[str]]]`
- **`v3_process_pending`** = `SkipJsonSchema[Optional[bool]]`
- **`v3_rewrites`** = `SkipJsonSchema[Optional[int]]`
- **`backfilled`** = `SkipJsonSchema[Optional[bool]]`
- **`processing_tier`** = `Optional[Literal['historical']]`
- **`summary_on_open`** = `Optional[bool]`
- **`source`** = `Optional[ConversationSource]`
- **`language`** = `Optional[str]`
- **`uses_custom_stt`** = `bool`
- **`record_lane_owner`** = `SkipJsonSchema[str | None]`
- **`record_audio_partial`** = `Optional[RecordAudioPartial]`
- **`structured`** = `Structured`
- **`client_processing`** = `Optional[ClientProcessing]`
- **`processing_state`** = `Optional[ConversationProcessingState]`
- **`summary_retryable`** = `Optional[bool]`
- **`home_step`** = `SkipJsonSchema[Optional[Literal['ready', 'transcribing', 'writing_notes', 'failed', 'noise']]]`
- **`transcription_wait`** = `SkipJsonSchema[Optional[Literal['overdue']]]`
- **`transcript_segments`** = `List[TranscriptSegment]`
- **`transcript_segments_compressed`** = `Optional[bool]`
- **`geolocation`** = `Optional[Geolocation]`
- **`photos`** = `List[ConversationPhoto]`
- **`audio_files`** = `List[AudioFile]`
- **`conversation_audio`** = `Optional[ConversationAudio]`
- **`private_cloud_sync_enabled`** = `bool`
- **`audio_timeline`** = `Optional[AudioTimelineProvenance]`
- **`capture_evidence`** = `Optional[CaptureEvidenceMetadata]`
- **`capture_coverage`** = `Optional[Literal['unknown', 'incomplete', 'mapped']]`
- **`excluded_speakers`** = `Optional[List[int]]`
- **`speaker_resolution`** = `Optional[ConversationSpeakers]`
- **`speaker_match_scores`** = `SkipJsonSchema[Optional[List[Dict[str, Any]]]]`
- **`owner_recognition_diagnostics`** = `SkipJsonSchema[Optional[Dict[str, Any]]]`
- **`screenshot_sharing_enabled`** = `bool`
- **`apps_results`** = `List[AppResult]`
- **`suggested_summarization_apps`** = `List[str]`
- **`plugins_results`** = `List[PluginResult]`
- **`user_corrections`** = `List[Dict]`
- **`user_overview`** = `Optional[str]`
- **`user_title`** = `SkipJsonSchema[Any]`
- **`external_data`** = `Optional[Dict]`
- **`app_id`** = `Optional[str]`
- **`capture_group`** = `Optional[CaptureGroup]`
- **`_capture_group_member_context`** = `Optional[Dict[str, Any]]`
- **`content_kind`** = `Optional[ContentKind]`
- **`discarded`** = `bool`
- **`imported`** = `bool`
- **`visibility`** = `ConversationVisibility`
- **`starred`** = `bool`
- **`processing_memory_id`** = `Optional[str]`
- **`processing_conversation_id`** = `Optional[str]`
- **`status`** = `Optional[ConversationStatus]`
- **`is_locked`** = `bool`
- **`deferred`** = `bool`
- **`processing_deferred`** = `bool`
- **`data_protection_level`** = `Optional[str]`
- **`folder_id`** = `Optional[str]`
- **`is_call`** = `Optional[bool]`
- **`call_platform`** = `Optional[str]`
- **`calendar_event_id`** = `Optional[str]`
- **`geolocation_scope`** = `Optional[Literal['owner']]`
- **`other_participants_location`** = `Optional[Literal['remote']]`
- **`call_id`** = `Optional[str]`
- **`calendar_event`** = `Optional[CalendarEventLink]`
- **`client_device_id`** = `Optional[str]`
- **`client_platform`** = `Optional[str]`
- **`finalization_engine`** = `SkipJsonSchema[Any]`
- **`finalization_owner_epoch`** = `SkipJsonSchema[Any]`
- **`meeting_treatment_eligible`** = `bool`
- **`meeting_treatment_reason`** = `Optional[str]`
- **`meeting_duration_s`** = `Optional[float]`
- **`meeting_dedup_speech_s`** = `Optional[float]`

### `__init__(self, **data)`

### `python_finalization_owned(self) -> bool`

`@property`

### `get_transcript(self, include_timestamps: bool, people: List[Person] = None, user_name: str = None) -> str`

### `get_photos_descriptions(self, include_timestamps: bool = False) -> str`

### `get_person_ids(self) -> List[str]`

### `as_dict_cleaned_dates(self)`

**Internal methods**

### `_serialize_current_note_claims(self, structured, handler)`

`@field_serializer('structured', mode='wrap')`

### `_project_capture_coverage(cls, data)`

`@model_validator(mode='before')` `@classmethod`

### `_project_excluded_speakers(cls, data)`

`@model_validator(mode='before')` `@classmethod`

### `_validate_owner_diagnostics(cls, value)`

`@field_validator('owner_recognition_diagnostics', mode='before')` `@classmethod`

### `_validate_match_scores(cls, value)`

`@field_validator('speaker_match_scores', mode='before')` `@classmethod`

### `_collect_match_scores(self)`

`@model_validator(mode='after')`

### `_serialize_match_scores(self, handler, info)`

`@model_serializer(mode='wrap')`

## class `ConversationMutationResponse(BaseModel)`

Canonical conversation snapshot returned after a user mutation.

- **`status`** = `str`
- **`conversation`** = `Conversation`

## class `SetConversationTitleOperation(BaseModel)`

User-owned title mutation carried by the durable sync endpoint.

- **`model_config`** = `{'extra': 'forbid'}`
- **`type`** = `Literal['set_title']`
- **`title`** = `str`

## class `SetConversationStarredOperation(BaseModel)`

User-owned starred mutation carried by the durable sync endpoint.

- **`model_config`** = `{'extra': 'forbid'}`
- **`type`** = `Literal['set_starred']`
- **`starred`** = `bool`

## class `ConversationSyncMutationRequest(BaseModel)`

One immutable client intent against a known canonical revision.

- **`model_config`** = `{'extra': 'forbid'}`
- **`client_mutation_id`** = `str`
- **`base_revision`** = `datetime`
- **`operation`** = `ConversationSyncOperation`

## class `ConversationSyncState(BaseModel)`

Compact canonical projection needed to settle an optimistic mutation.

- **`revision`** = `datetime`
- **`title`** = `Optional[str]`
- **`starred`** = `bool`
- **`folder_id`** = `Optional[str]`
- **`visibility`** = `ConversationVisibility`

## class `ConversationSyncMutationResponse(BaseModel)`

Durable response replayed byte-for-byte for one mutation id.

- **`status`** = `Literal['ok']`
- **`client_mutation_id`** = `str`
- **`conversation_id`** = `str`
- **`conversation`** = `ConversationSyncState`

## class `ConversationSyncConflictResponse(BaseModel)`

Typed immutable conflict recorded for a stale mutation attempt.

- **`status`** = `Literal['conflict']`
- **`code`** = `Literal['base_revision_mismatch', 'mutation_id_reused', 'revision_unavailable']`
- **`client_mutation_id`** = `str`
- **`conversation_id`** = `str`
- **`conversation`** = `Optional[ConversationSyncState]`

## class `CreateConversation(BaseModel)`

- **`content_kind`** = `SkipJsonSchema[Optional[ContentKind]]`
- **`capture_timezone`** = `Optional[str]`
- **`started_at`** = `datetime`
- **`finished_at`** = `datetime`
- **`transcript_segments`** = `List[TranscriptSegment]`
- **`geolocation`** = `Optional[Geolocation]`
- **`photos`** = `List[ConversationPhoto]`
- **`source`** = `ConversationSource`
- **`language`** = `Optional[str]`
- **`processing_conversation_id`** = `Optional[str]`
- **`calendar_meeting_context`** = `Optional[CalendarMeetingContext]`
- **`folder_id`** = `Optional[str]`
- **`is_locked`** = `bool`
- **`private_cloud_sync_enabled`** = `bool`
- **`client_device_id`** = `Optional[str]`
- **`client_platform`** = `Optional[str]`
- **`external_data`** = `Optional[Dict]`

### `ignore_client_content_kind(cls, value)`

`@field_validator('content_kind', mode='before')` `@classmethod`

### `discard_client_meeting_provenance(cls, value)`

`@field_validator('calendar_meeting_context', mode='before')` `@classmethod`

### `discard_nested_meeting_provenance(cls, value)`

`@field_validator('external_data', mode='before')` `@classmethod`

### `get_transcript(self, include_timestamps: bool, people: List[Person] = None, user_name: str = None) -> str`

### `get_person_ids(self) -> List[str]`

## class `ProcessConversationRequest(BaseModel)`

- **`calendar_meeting_context`** = `Optional[CalendarMeetingContext]`
- **`client_processing`** = `Optional[Any]`

### `discard_client_provenance(cls, value)`

`@field_validator('calendar_meeting_context', mode='before')` `@classmethod`

## class `ExternalIntegrationCreateConversation(BaseModel)`

- **`content_kind`** = `SkipJsonSchema[Optional[ContentKind]]`
- **`started_at`** = `Optional[datetime]`
- **`finished_at`** = `Optional[datetime]`
- **`text`** = `str`
- **`text_source`** = `ExternalIntegrationConversationSource`
- **`text_source_spec`** = `Optional[str]`
- **`geolocation`** = `Optional[Geolocation]`
- **`source`** = `ConversationSource`
- **`language`** = `Optional[str]`
- **`calendar_meeting_context`** = `SkipJsonSchema[Optional[CalendarMeetingContext]]`
- **`app_id`** = `Optional[str]`
- **`client_device_id`** = `Optional[str]`
- **`client_platform`** = `Optional[str]`

### `ignore_client_content_kind(cls, value)`

`@field_validator('content_kind', mode='before')` `@classmethod`

### `ignore_client_meeting_context(cls, value)`

`@field_validator('calendar_meeting_context', mode='before')` `@classmethod`

### `get_transcript(self, include_timestamps: bool) -> str`

### `get_person_ids(self) -> List[str]`

## class `CreateConversationResponse(BaseModel)`

- **`conversation`** = `Conversation`
- **`messages`** = `List[Message]`

## class `ConversationFinalizationStatusResponse(BaseModel)`

Customer-visible projection of one durable finalization job.

- **`job_id`** = `str`
- **`status`** = `str`
- **`terminal`** = `bool`
- **`retryable`** = `bool`
- **`attempt_count`** = `int`
- **`task_retry_count`** = `int`
- **`meeting_treatment_eligible`** = `bool`
- **`terminal_outcome`** = `Literal['success', 'failure', 'stale', 'unknown']`
- **`fanout_status`** = `Literal['pending', 'leased', 'completed', 'fenced', 'unknown']`

## class `CreateMemoryResponse(BaseModel)`

- **`memory`** = `Conversation`
- **`messages`** = `List[Message]`

## class `SetConversationEventsStateRequest(BaseModel)`

- **`events_idx`** = `List[int]`
- **`values`** = `List[bool]`

### `validate_parallel_arrays(self)`

`@model_validator(mode='after')`

## class `SetConversationActionItemsStateRequest(BaseModel)`

- **`items_idx`** = `List[int]`
- **`values`** = `List[bool]`

### `validate_parallel_arrays(self)`

`@model_validator(mode='after')`

## class `BulkAssignSegmentsRequest(BaseModel)`

- **`segment_ids`** = `List[str]`
- **`assign_type`** = `str`
- **`value`** = `Optional[str]`

## class `UpdateSegmentTextRequest(BaseModel)`

- **`segment_id`** = `str`
- **`text`** = `str`

## class `UpdateSummaryRequest(BaseModel)`

- **`app_id`** = `Optional[str]`
- **`content`** = `str`

## class `DeleteActionItemRequest(BaseModel)`

- **`description`** = `str`
- **`completed`** = `bool`

## class `UpdateActionItemDescriptionRequest(BaseModel)`

- **`old_description`** = `str`
- **`description`** = `str`

## class `SearchRequest(BaseModel)`

- **`query`** = `str`
- **`page`** = `Optional[int]`
- **`per_page`** = `Optional[int]`
- **`include_discarded`** = `Optional[bool]`
- **`start_date`** = `Optional[str]`
- **`end_date`** = `Optional[str]`
- **`speaker_id`** = `Optional[str]`

## class `TestPromptRequest(BaseModel)`

- **`prompt`** = `str`

## class `MergeConversationsRequest(BaseModel)`

Request model for merging multiple conversations.

- **`conversation_ids`** = `List[str]`
- **`reprocess`** = `bool`

## class `MergeConversationsResponse(BaseModel)`

Response model for merge initiation.

- **`status`** = `str`
- **`message`** = `str`
- **`warning`** = `Optional[str]`
- **`conversation_ids`** = `List[str]`
- **`merged_conversation_id`** = `Optional[str]`

## class `SpeakerAnalytics(BaseModel)`

- **`speaker`** = `str`
- **`person_id`** = `Optional[str]`
- **`is_user`** = `bool`
- **`talk_seconds`** = `float`
- **`word_count`** = `int`
- **`words_per_minute`** = `float`
- **`talk_share`** = `float`

## class `ConversationAnalytics(BaseModel)`

- **`conversation_id`** = `str`
- **`total_seconds`** = `float`
- **`total_words`** = `int`
- **`words_per_minute`** = `float`
- **`speaker_count`** = `int`
- **`speakers`** = `List[SpeakerAnalytics]`

## class `LiveConversation(BaseModel)`

- **`id`** = `str`
- **`structured`** = `Structured`
- **`started_at`** = `datetime`
- **`finished_at`** = `Optional[datetime]`
- **`created_at`** = `datetime`
- **`status`** = `ConversationStatus`
- **`tile_state`** = `Optional[Literal['live', 'transcribing', 'writing', 'done', 'failed']]`
- **`is_locked`** = `SkipJsonSchema[Optional[bool]]`
- **`v3_recording_ids`** = `SkipJsonSchema[Optional[List[str]]]`

## class `ConversationsLiveResponse(BaseModel)`

- **`v3`** = `bool`
- **`conversation`** = `Optional[LiveConversation]`

## Functions

### `project_shared_conversation(conversation: 'Conversation', people: List[Person]) -> SharedConversationResponse`
