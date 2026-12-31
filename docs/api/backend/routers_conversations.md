# `routers.conversations`

<small>`routers/conversations.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/conversations.py)</small>

HTTP surface for /v1/conversations: CRUD, merge, visibility, search, photos
and per-conversation action items.

Routes stay policy-only -- auth, request shaping, generated-compute admission --
while encryption, visibility and revision fencing live in database/conversations;
a second copy of those codecs here would bypass the at-rest protection.

**`_CLIENT_PROCESSING_BIND_REPORT_KEY`** = `'_client_processing_bind_report'`

**`REPROCESS_IN_PROGRESS_ERROR_DETAIL`** = `{'code': 'conversation_processing_in_progress', 'message': 'Conversation is already being processed'}`

**`LEGACY_SEGMENT_INDEX_PREFIX`** = `'#index:'`

**`CONVERSATION_DELETE_GATE_WAIT_SECONDS`** = `20.0`

**`ACCEPTED_ERASURE_GATE_WAIT_SECONDS`** = `45.0`

**`_SUGGESTED_APP_HYDRATION_CONCURRENCY`** = `3`


## class `ConversationSearchItem(Conversation)`

Search hit: base conversation fields plus optional transcript match evidence.

- **`match_snippets`** = `List[TranscriptMatchSnippet]`

## class `SearchConversationsResponse(BaseModel)`

- **`items`** = `List[ConversationSearchItem]`
- **`total_pages`** = `int`
- **`current_page`** = `int`
- **`per_page`** = `int`

## class `ConversationStatusResponse(BaseModel)`

- **`status`** = `str`

## class `ConversationsCountResponse(BaseModel)`

- **`count`** = `int`
- **`sources`** = `List[str] | None`

## class `HiddenNoiseDayCount(BaseModel)`

- **`date`** = `str`
- **`count`** = `int`

## class `HiddenNoiseCountsResponse(BaseModel)`

- **`tz`** = `str`
- **`start_date`** = `datetime`
- **`end_date`** = `datetime`
- **`days`** = `List[HiddenNoiseDayCount]`
- **`total`** = `int`
- **`truncated`** = `bool`

## class `ConversationRecordingResponse(BaseModel)`

- **`has_recording`** = `bool`

## class `ConversationSuggestedAppsResponse(BaseModel)`

- **`suggested_apps`** = `List[App]`
- **`conversation_id`** = `str`

## class `ConversationTestPromptResponse(BaseModel)`

- **`summary`** = `str`

## class `LinkCalendarEventRequest(BaseModel)`

- **`event_id`** = `str`

## class `_DeferredCleanup` *(internal)*

``BackgroundTasks`` stand-in for the runner: deferred cleanup runs after the gate is released.

### `__init__(self)`

### `add_task(self, func, *args, **kwargs) -> None`

## class `ShareRecipient(BaseModel)`

- **`name`** = `Optional[str]`
- **`email`** = `str`

## class `ShareRecipientsResponse(BaseModel)`

- **`recipients`** = `List[ShareRecipient]`

## class `SendShareEmailRequest(BaseModel)`

- **`recipient_emails`** = `List[str]`

## class `SendShareEmailResponse(BaseModel)`

- **`sent_to`** = `List[str]`

## class `ConversationTopicRequest(BaseModel)`

- **`model_config`** = `{'extra': 'forbid'}`
- **`transcript`** = `str`
- **`conversation_language`** = `Optional[str]`

## class `ConversationTopicResponse(BaseModel)`

- **`model_config`** = `{'extra': 'forbid'}`
- **`emoji`** = `str`
- **`title`** = `str`

## Functions

### `get_live_conversation(uid: str = Depends(auth.get_current_user_uid), channel: Optional[str] = Header(None, alias=APP_CHANNEL_HEADER))`

`@router.get('/v1/conversations/live', response_model=ConversationsLiveResponse, response_model_exclude_unset=True)`

### `process_in_progress_conversation(request: ProcessConversationRequest = None, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'conversations:create')))`

`@router.post('/v1/conversations', response_model=CreateConversationResponse, responses={404: {'description': 'No in-progress conversation was found'}, 500: {'description': 'Conversation processing failed', 'content': {'application/json': {'schema': {'type': 'object', 'required': ['detail'], 'properties': {'detail': {'type': 'string'}}}}}}, 503: {'description': 'Transient provider failure; the in-progress conversation is recoverable and may be retried', 'content': {'application/json': {'schema': {'type': 'object', 'required': ['detail'], 'properties': {'detail': {'type': 'object', 'required': ['code', 'message'], 'properties': {'code': {'type': 'string', 'enum': ['conversation_processing_retryable']}, 'message': {'type': 'string'}}}}}}}}}, tags=['conversations'])`

### `finalize_conversation(conversation_id: str, request: ProcessConversationRequest = None, http_request: Request = None, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'conversations:create')))`

`@router.post('/v1/conversations/{conversation_id}/finalize', response_model=CreateConversationResponse, tags=['conversations'])`

Finalize exactly one backend conversation.

Unlike POST /v1/conversations, this does not operate on the user's Redis
"current in-progress" pointer, so desktop retry/rotation cannot accidentally
finalize a newer recording.

### `get_conversation_finalization_status(conversation_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/conversations/{conversation_id}/finalization', response_model=ConversationFinalizationStatusResponse, tags=['conversations'])`

### `reprocess_conversation(conversation_id: str, language_code: Optional[str] = None, app_id: Optional[str] = None, source: Optional[Literal['omi']] = None, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'conversations:reprocess')), response: Response = None, background_tasks: BackgroundTasks = None)`

`@router.post('/v1/conversations/{conversation_id}/reprocess', response_model=Conversation, responses={400: {'description': 'The selected app cannot summarize conversations, or app_id was combined with source=omi'}, 403: {'description': 'The selected app is not available to this user'}, 404: {'description': 'The conversation or selected app does not exist'}, 409: {'description': 'The selected app is disabled or not enabled by this user, or the conversation is already being processed (detail code conversation_processing_in_progress)'}, 500: {'description': 'Conversation processing failed', 'content': {'application/json': {'schema': {'type': 'object', 'required': ['detail'], 'properties': {'detail': {'type': 'string'}}}}}}, 502: {'description': 'The selected app produced no summary (detail code app_result_failed)'}, 503: {'description': 'Transient provider failure; the in-progress conversation is recoverable and may be retried', 'content': {'application/json': {'schema': {'type': 'object', 'required': ['detail'], 'properties': {'detail': {'type': 'object', 'required': ['code', 'message'], 'properties': {'code': {'type': 'string', 'enum': ['conversation_processing_retryable']}, 'message': {'type': 'string'}}}}}}}}}, tags=['conversations'])`

Whenever a user wants to reprocess a conversation, or wants to force process a discarded one
:param conversation_id: The ID of the conversation to reprocess
:param language_code: Optional language code to use for processing
:param app_id: Optional app ID to use for processing (if provided, only this app will be triggered)
:param source: ``omi`` asks for Omi's own notes only: neither the preferred app nor a suggested
    app runs. Omitted keeps the legacy meaning (Omi notes plus the user's preferred app).
:return: The updated conversation after reprocessing.

### `execute_reprocess(uid, conversation_id, conversation, language_code, app_id, explicit_app, was_discarded, background_tasks, response, *, first_party_only: bool = False, user_kept: bool = False, derived_effects_transcript_sha256: Optional[str] = None)`

### `get_conversations(request: Request = None, response: Response = None, limit: PositiveLimit = 100, offset: NonNegativeOffset = 0, statuses: Optional[str] = 'processing,completed', include_discarded: bool = False, sources: Optional[str] = Query(None, description='Comma-separated source filter (e.g. friend,omi); combine with statuses only for one source.'), start_date: Optional[datetime] = Query(None, description='Filter by start date (inclusive)'), end_date: Optional[datetime] = Query(None, description='Filter by end date (inclusive)'), folder_id: Optional[str] = Query(None, description='Filter by folder ID'), starred: Optional[bool] = Query(None, description='Filter by starred status'), cursor: Optional[str] = Query(None, description="Opaque page cursor from a previous response's X-Omi-Next-Cursor header; when accepted it replaces offset. An unknown or stale cursor falls back to offset."), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/conversations', response_model=List[Conversation], tags=['conversations'], description='List responses may omit detail-only fields such as transcript_segments. Clients should treat omitted transcript_segments as unknown/not loaded, not as an empty transcript. Large accounts can outrun the request budget; such responses return a partial newest-first array with the X-Omi-List-Truncated: true header instead of a 504 (#11831).')`

### `get_hidden_noise_counts(start_date: datetime = Query(..., description='Inclusive start instant; naive timestamps use UTC'), end_date: datetime = Query(..., description='Inclusive end instant; maximum window is 31 days'), tz: str = Query('UTC', description='IANA timezone for local created_at day buckets'), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/conversations/hidden-noise-counts', tags=['conversations'], response_model=HiddenNoiseCountsResponse)`

Count hidden noise/media without gating on MEDIA_NOISE_MODE for this uid.

Zero-count days are omitted. A 1000-row scan cap sets truncated=true when
hit; days and total then represent lower bounds. Locked rows are eligible;
deletion/merge tombstones never count; Dream duplicates count because the
include_discarded reveal list shows them. No hidden rows
returns empty days and total=0, even when the media/noise mode is disabled.

### `get_conversations_count(statuses: Optional[str] = Query(None, description='Comma-separated status filter (e.g. processing,completed)'), include_discarded: bool = Query(False), start_date: Optional[datetime] = Query(None, description='Filter by start date (inclusive)'), end_date: Optional[datetime] = Query(None, description='Filter by end date (inclusive)'), folder_id: Optional[str] = Query(None, description='Filter by folder ID'), starred: Optional[bool] = Query(None, description='Filter by starred status'), sources: Optional[str] = Query(None, description='Comma-separated source filter (e.g. friend,omi); combine with statuses only for one source.'), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/conversations/count', tags=['conversations'], response_model=ConversationsCountResponse)`

### `get_conversation_by_id(conversation_id: str, source: Optional[str] = Query(None, description='Optional provenance constraint for a detail read'), include_discarded: Optional[bool] = Query(None), uid: str = Depends(auth.get_current_user_uid), include_translations: bool = Query(False), translation_cursor: Optional[str] = Query(None), response: Response = None, request: Request = None)`

`@router.get('/v1/conversations/{conversation_id}', response_model=Conversation, tags=['conversations'], description='Detail responses include transcript fields when available. Locked or redacted conversations may include an empty transcript_segments array even though transcript data exists.')`

### `patch_conversation_title(conversation_id: str, title: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/conversations/{conversation_id}/title', tags=['conversations'], response_model=ConversationMutationResponse)`

### `unlink_calendar_event(conversation_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/conversations/{conversation_id}/calendar-event', tags=['conversations'], response_model=ConversationStatusResponse)`

Unlink a calendar event from a conversation.
This removes the calendar_event field from the conversation.

### `async link_calendar_event(conversation_id: str, request: LinkCalendarEventRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/conversations/{conversation_id}/calendar-event', response_model=CalendarEventLink, tags=['conversations'])`

Link a specific Google Calendar event to an existing conversation.
Fetches the event details and stores the calendar_event on the conversation.

### `async auto_link_calendar_event(conversation_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/conversations/{conversation_id}/calendar-event/auto-link', response_model=CalendarEventLink, tags=['conversations'])`

Auto-link a conversation to the best overlapping Google Calendar event.
Uses the conversation's started_at/finished_at to find a matching event.
Returns 404 if no overlapping event is found.

### `separate_conversation_from_capture_group(conversation_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/conversations/{conversation_id}/capture-group/separate', response_model=StatusResponse, tags=['conversations'], description='Separate this conversation from the capture group (one event recorded by several devices) it belongs to. The decision is sticky: this capture is never regrouped with the members it left. Idempotent.')`

### `patch_conversation_summary(conversation_id: str, data: UpdateSummaryRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/conversations/{conversation_id}/summary', tags=['conversations'], response_model=ConversationStatusResponse)`

### `patch_conversation_segment_text(conversation_id: str, data: UpdateSegmentTextRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/conversations/{conversation_id}/segments/text', tags=['conversations'], response_model=ConversationStatusResponse)`

### `get_conversation_photos(conversation_id: str, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'frame_requests:read')))`

`@router.get('/v1/conversations/{conversation_id}/photos', response_model=List[ConversationPhoto], tags=['conversations'])`

### `get_conversation_transcripts_by_models(conversation_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/conversations/{conversation_id}/transcripts', response_model=dict[str, List[TranscriptSegment]], tags=['conversations'])`

### `delete_conversation(conversation_id: str, background_tasks: BackgroundTasks, cascade: bool = Query(False), http_request: Request = None, uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/conversations/{conversation_id}', status_code=204, tags=['conversations'])`

### `erase_accepted_conversation(uid: str, conversation_id: str, audio_source_ids: List[str]) -> None`

The obligation runner's cascade erasure of an accepted delete; raises while the gate is busy.

It is the request's own cascade, serialized behind same-account erasures and
re-run whole on retry (every step is idempotent). Merge donors recorded at
acceptance keep their canonical audio owed even after the row is gone.

### `conversation_has_audio_recording(conversation_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/conversations/{conversation_id}/recording', response_model=ConversationRecordingResponse, tags=['conversations'])`

### `set_conversation_events_state(conversation_id: str, data: SetConversationEventsStateRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/conversations/{conversation_id}/events', response_model=ConversationStatusResponse, tags=['conversations'])`

### `set_action_item_status(data: SetConversationActionItemsStateRequest, conversation_id: str, uid = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/conversations/{conversation_id}/action-items', response_model=ConversationStatusResponse, tags=['conversations'])`

### `update_action_item_description(conversation_id: str, data: UpdateActionItemDescriptionRequest, uid = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/conversations/{conversation_id}/action-items/{action_item_idx}', response_model=ConversationStatusResponse, tags=['conversations'])`

### `delete_action_item(data: DeleteActionItemRequest, conversation_id: str, uid = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/conversations/{conversation_id}/action-items', response_model=ConversationStatusResponse, tags=['conversations'])`

### `set_assignee_conversation_segment(conversation_id: str, segment_idx: int, assign_type: str, value: Optional[str] = None, use_for_speech_training: bool = True, uid: str = Depends(auth.get_current_user_uid), background_tasks: BackgroundTasks = None)`

`@router.patch('/v1/conversations/{conversation_id}/segments/{segment_idx}/assign', response_model=Conversation, tags=['conversations'])`

### `set_assignee_conversation_speaker(conversation_id: str, speaker_id: int, assign_type: str, value: Optional[str] = None, data: Optional[BulkAssignSegmentsRequest] = None, use_for_speech_training: bool = True, uid: str = Depends(auth.get_current_user_uid), background_tasks: BackgroundTasks = None, start: Annotated[Optional[float], Query(description='Range start in conversation-offset seconds (inclusive)')] = None, end: Annotated[Optional[float], Query(description='Range end in conversation-offset seconds (exclusive)')] = None)`

`@router.patch('/v1/conversations/{conversation_id}/assign-speaker/{speaker_id}', operation_id='set_assignee_conversation_segment_v1_conversations__conversation_id__assign_speaker__speaker_id__patch', response_model=Conversation, tags=['conversations'])`

### `assign_segments_bulk(conversation_id: str, data: BulkAssignSegmentsRequest, background_tasks: BackgroundTasks, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/conversations/{conversation_id}/segments/assign-bulk', response_model=Conversation, tags=['conversations'])`

### `set_conversation_visibility(conversation_id: str, value: ConversationVisibility, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/conversations/{conversation_id}/visibility', tags=['conversations'], response_model=ConversationStatusResponse)`

### `get_conversation_share_recipients(conversation_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/conversations/{conversation_id}/share-recipients', tags=['conversations'], response_model=ShareRecipientsResponse)`

Who the meeting summary could be sent to: calendar-detected participants minus the owner.

### `send_conversation_share_email(conversation_id: str, request: SendShareEmailRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/conversations/{conversation_id}/share-email', tags=['conversations'], response_model=SendShareEmailResponse)`

Send the meeting summary to the addresses the owner chose.

The card lets the owner type a recipient, so the address is theirs to pick
rather than something we detected; detection only prefills the field. What
keeps this from being an open relay is unchanged: the sender must own the
conversation, the mail carries only that conversation's own summary and
share link with the owner as reply-to, the request schema caps how many
addresses one send may carry, and a per-owner daily quota bounds the total.
Sending
makes the conversation link-visible first (same contract as copying the
share link) so the emailed link resolves.

### `set_conversation_starred(conversation_id: str, starred: bool, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/conversations/{conversation_id}/starred', tags=['conversations'], response_model=ConversationMutationResponse)`

### `get_shared_conversation_by_id(conversation_id: str)`

`@router.get('/v1/conversations/{conversation_id}/shared', tags=['conversations'], response_model=SharedConversationResponse)`

### `async generate_conversation_topic_endpoint(body: ConversationTopicRequest, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'conversations:topic')))`

`@router.post('/v1/conversations/topic', response_model=ConversationTopicResponse, tags=['conversations'])`

Return-only emoji + short title through the managed conv_structure feature.

Does not write Firestore. Desktop clients call this for the fast provisional title
on a just-saved conversation instead of inventing one via Anthropic Haiku chat
completions; full backend processing still overwrites it later.

### `async search_conversations_endpoint(search_request: SearchRequest, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'conversations:search')), request: Request = None, response: Response = None)`

`@router.post('/v1/conversations/search', response_model=SearchConversationsResponse, tags=['conversations'])`

### `async search_task_conversation_candidates(search_request: SearchRequest, uid: str, *, budget: ListReadBudget) -> Dict[str, Any]`

Internal task discovery, with raw pagination and no access writes.

### `async get_conversation_suggested_apps(conversation_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/conversations/{conversation_id}/suggested-apps', response_model=ConversationSuggestedAppsResponse, tags=['conversations'])`

### `get_conversation_analytics(conversation_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/conversations/{conversation_id}/analytics', response_model=ConversationAnalytics, tags=['conversations'])`

Per-speaker analytics for a conversation (issue #4481).

Returns each speaker's talk time, word count, and words per minute, plus the
conversation totals. Speakers are the account owner ("You"), identified people
(resolved to their name), and any remaining diarization speakers.

### `test_prompt(conversation_id: str, request: TestPromptRequest, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'test:prompt')))`

`@router.post('/v1/conversations/{conversation_id}/test-prompt', response_model=ConversationTestPromptResponse, tags=['conversations'])`

### `merge_conversations(request: MergeConversationsRequest, background_tasks: BackgroundTasks, uid: str = Depends(auth.with_rate_limit(auth.get_current_user_uid, 'conversations:merge')))`

`@router.post('/v1/conversations/merge', response_model=MergeConversationsResponse, tags=['conversations'])`

Admit completed sources, merge into a new ID asynchronously, then notify the client.

### `open_historical_summary(conversation_id: str, response: Response = None, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/conversations/{conversation_id}/summary/open', response_model=Conversation, tags=['conversations'], description='Generate the one summary of a historical conversation (`summary_on_open: true`) when its owner opens it. Summary only: no memories, tasks, apps or notifications. `X-Omi-Summary-Outcome` is `existing` (no model call) or `generated`. Typed refusals: 404, 409 (`conversation_locked`, `conversation_discarded`, `not_historical`, `byok_keys_required`, `conversation_processing_in_progress`), 402, 429 with Retry-After, 502 `summary_unavailable`, 503 `historical_summary_disabled` or retryable `historical_summary_retry`.')`

### `async conversation_summary_stream(conversation_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/conversations/{conversation_id}/summary/stream', tags=['conversations'], response_class=StreamingResponse, responses={200: {'content': {'text/event-stream': {'schema': {'type': 'string'}}}}, 409: {'description': 'Another summary writer holds the lease; poll conversation detail.', 'content': {'application/json': {'schema': {'type': 'object', 'properties': {'detail': {'type': 'string', 'const': 'summary_in_progress'}}, 'required': ['detail']}}}}})`

### `async conversation_live_catchup_stream(conversation_id: str, uid: str = Depends(auth.get_current_user_uid), request: Request = cast(Request, None))`

`@router.get('/v1/conversations/{conversation_id}/summary/live-catchup/stream', tags=['conversations'], response_class=StreamingResponse, responses={200: {'content': {'text/event-stream': {'schema': {'type': 'string'}}}}})`

## Internal functions

### `_heal_locked_conversations_if_eligible(uid: str, conversations: List[Dict[str, Any]]) -> None`

### `_get_valid_conversation_by_id(uid: str, conversation_id: str, *, follow_sync_bridge: bool = False, allow_recording: bool = False) -> dict`

### `_speaker_assignment(segment: TranscriptSegment) -> str`

### `_speaker_assignment_kind(assignment: str) -> str`

### `_emit_speaker_identity_confirmed(*, uid: str, conversation_id: str, scope: str, before: List[str], after: List[str]) -> None`

### `_enrich_deferred_conversation(uid: str, conversation: dict) -> dict`

First open of a lazily-deferred desktop conversation. The LLM enrichment (summary, action
items, memories, embeddings, app results) takes ~10s, so we run it in the BACKGROUND and return
the conversation immediately: the client gets an instant open (transcript already present) and
polls until `status` flips to `completed`. The `deferred` flag is cleared atomically with the
admission-lease renewal so the stale-processing sweep cannot terminalize the row between clear
and first heartbeat. On enrichment failure the flag is re-armed and status reset to completed
so the next open retries cleanly instead of spinning.

### `_projection_provenance_for_log(raw: Any) -> tuple[Any, Any, Any]`

Pull provenance for logs. Never raises; never returns body text.

### `_log_client_projection_rejected(reason: str, raw: Any) -> None`

Content-free reject log. Provenance may be missing or malformed.

### `_accepted_client_projection(raw: Any, segments: Any) -> Optional[ClientProcessing]`

Bind a client projection to the persisted transcript, or drop it.

Schema failures and hash mismatch are not request errors: the conversation
still finalizes under the funded processing policy. Warnings are content-free
(reason plus provenance only — never transcript or body).

### `_drop_display_projection(conversation: Conversation) -> None`

Clear the in-memory projection after a transcript mutation invalidated storage.

Consults ``PROJECTION_FAMILY_FIELDS`` rather than naming the field, so a
sibling projection classified there is dropped here too without a code change.

### `_projection_bind_report() -> dict[str, bool]`

### `_carry_projection_bind_report(extra_updates: dict[str, Any]) -> dict[str, bool]`

Attach an out-parameter the transactional bind fills. Never persisted.

### `_echo_submitted_projection_if_bound(conversation: Conversation, client_projection: Optional[ClientProcessing], bind_report: dict[str, bool]) -> Optional[ClientProcessing]`

Attach the submitted projection only when THIS transaction stored it.

The bind report is the transaction's answer. A later request's projection
on the document is not this request's, and a rejected candidate must not
appear in the response.

### `_bind_late_client_projection(uid: str, conversation: Conversation, raw: Any) -> Conversation`

Idempotency hit: bind a late projection to the stored transcript.

Updates only ``client_processing``. Never touches ``structured``, never
re-enters processing, never reprocesses. Invalid, mismatched, or missing
projection: return the existing conversation unchanged (still not a 422).
The write re-checks the digest against the transactional snapshot so a
T2 segment update cannot resurrect a T1 projection.

### `_reprocess_succeeded(result: Any, app_id: Optional[str]) -> bool`

Attention outcome for one user reprocess.

An explicit app selection succeeds on that app's non-empty result: it is the
summary the user asked for, and an empty notes overview must not mark it
failed. Otherwise the regenerated Omi notes overview decides.

### `_validate_reprocess_app_selection(uid: str, app_id: str) -> App`

Resolve one explicit selection before reprocessing mutates the conversation.

### `_event_to_calendar_event_link(event: dict) -> Optional[CalendarEventLink]`

Convert a raw Google Calendar event to CalendarEventLink model.

### `_same_account_delete_running(uid: str, db_client) -> bool`

### `_gate_busy_with_same_account_delete(error: BaseException, uid: str, db_client) -> bool`

### `_legal_hold_defers_delete(uid: str) -> bool`

True when the account is under an active legal hold and deferral is on.

P7 Decision 4: a hold blocks physical disposal, never product access. Without
this, a non-cascade delete never consulted the hold and physically erased the
record, audio and frames. Kill switch: ``LEGAL_HOLD_DEFER_SINGLE_DELETE=false``
restores the previous behavior. An unreadable hold authority raises, and the
caller maps it to ``account_gate_busy`` like every other fenced delete.

### `_accept_held_conversation_delete(uid: str, conversation_id: str, cascade: bool, http_request: Request) -> Response | None`

Hide and retain a held account's conversation; physical erasure waits for release.

A cascade delete still owes its erasure: the runner finishes it ``held`` and
re-checks hourly, then erases after release. A non-cascade delete arms no
erasure (the runner only cascades); the tombstone marks it for release review.
The hold lives on another Firestore client, so it cannot join the tombstone
transaction: a non-cascade accept re-reads it after commit. A release that
landed in between may have scanned before the tombstone existed, so the
request returns ``None`` and the caller deletes normally.

### `_accept_conversation_delete(uid: str, conversation_id: str, http_request: Request) -> Response`

### `_delete_conversation_under_gate(conversation_id, background_tasks, cascade, http_request, uid, memory_service, db_client, *, record_event = True)`

### `_assign_manual_speaker(conversation_id, assign_type, value, uid, background_tasks, *, segment_ids = None, speaker_id = None, segment_index = None, use_for_speech_training = True, time_range = None)`

### `async _search_exact_conversation_reference(exact_conversation_id: str, search_request: SearchRequest, uid: str, start_timestamp: Optional[int], end_timestamp: Optional[int], *, read_budget: ListReadBudget | None = None) -> Dict[str, Any]`

### `async _browse_speaker_conversations(search_request: SearchRequest, uid: str, start_timestamp: Optional[int], end_timestamp: Optional[int], request: Request | None, response: Response | None) -> Dict[str, Any]`

### `async _search_conversation_page(search_request: SearchRequest, uid: str, request: Request | None, response: Response | None, *, candidate_budget: ListReadBudget | None = None) -> Dict[str, Any]`

### `_hydrate_suggested_app(app_id: str, uid: str) -> Optional[App]`

One suggested app with full data (similar to /v1/apps), or None when unavailable.
