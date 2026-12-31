# `utils.conversations.process_conversation`

<small>`utils/conversations/process_conversation.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/process_conversation.py)</small>

Synchronous enrichment coordinator for a completed conversation: structuring,
summary, memories, action items, and app/goal triggers.

A ProcessingTrigger (default CAPTURE_END) selects the PROCESSING_MODES row that
fixes run-now, reprocess, first-open bypass and relevance policy, and expensive child
work fans out to the named executor lanes instead of running inline. The managed
vs custom-STT credit gates sit here so one path cannot bill the wrong budget
(backend/utils/conversations/ARCHITECTURE.md).

**`TERMINAL_NO_DERIVED_EFFECTS_FIELD`** = `'terminal_no_derived_effects'`

**`_INGRESS_CREATE_TYPES`** = `(CreateConversation, ExternalIntegrationCreateConversation)`


## class `AppUsageAttribution(str, Enum)`

Why an app execution is eligible (or ineligible) for usage history.

- **`AUTOMATIC_PROCESSING`** = `'automatic_processing'`
- **`EXPLICIT_SELECTION`** = `'explicit_selection'`
- **`NON_USER_REPROCESS`** = `'non_user_reprocess'`

## class `DerivedEffectsDisposition(str, Enum)`

What the durable finalizer should do after the coordinator persists.

RUN is the paid/legacy bundle (or the empty-bundle memory-extraction
fallback). TERMINAL_NO_DERIVED_EFFECTS is a successful persist that must
not extract memories or fan out the intelligence bundle. The finalizer
still writes the summary vector behind its winning claim.
Reporting persistence True alone is unsafe: the finalizer treats an empty
bundle as "extract memories now". The terminal value is also written onto
the Firestore document (see ``TERMINAL_NO_DERIVED_EFFECTS_FIELD``) so a
Cloud Tasks retry after a completed minimum still suppresses the bundle.

- **`RUN`** = `'run'`
- **`TERMINAL_NO_DERIVED_EFFECTS`** = `'terminal_no_derived_effects'`

## class `ExplicitAppSelectionFailedError(RuntimeError)`

A reprocess that named one summarization app ended without its result.

Raised by `trigger_conversation_apps` when an explicit `app_id` selection leaves no
non-empty result for that app — the execution failed (the executor loop
already logged the exception) or the model returned empty content.
First-party notes are a display fallback, not a substitute for the
selection the user made, so the reprocess boundary must surface a real
error instead of returning success with empty `apps_results` (SCA-359).

## Functions

### `trigger_conversation_apps(uid: str, conversation: Conversation, is_reprocess: bool = False, app_id: Optional[str] = None, explicit_app: Optional[App] = None, usage_attribution: Optional[AppUsageAttribution] = None, language_code: str = 'en', people: Optional[List[Person]] = None, preserve_existing_results: bool = False, replace_selected_result: bool = False, resumable_result_commit: Optional[Callable[[str, Mapping[str, Any]], bool]] = None, resumable_usage_commit: Optional[Callable[[str, UsageHistoryType], bool]] = None, resumable_effect_authorizer: Optional[Callable[[], None]] = None, first_party_only: bool = False) -> bool`

`@spelling_context_run`

Run the selected summary app for ``conversation``.

``first_party_only`` ("Summarize with Omi") skips preferred apps and suggestions.

### `update_goal_progress(uid: str, conversation: Conversation, *, idempotency_key_prefix: Optional[str] = None) -> bool`

Extract and update goal progress from conversation text.

### `extract_memories(uid: str, conversation: Conversation) -> None`

`@spelling_context_run` `@conversation_scope`

Extract one conversation's memories through the selected memory system.

Finalization workers and legacy async callers share this admission boundary.

### `send_new_memories_notification(user_id: str, memories: List[MemoryDB]) -> None`

### `apply_settled_enrichment(uid: str, conversation: Conversation) -> None`

Apply invisible effects using the same canonical and capture-policy writers.

### `save_structured_vector(uid: str, conversation: Conversation, update_only: bool = False) -> bool`

### `process_conversation(uid: str, language_code: str, conversation: Union[Conversation, CreateConversation, ExternalIntegrationCreateConversation], app_id: Optional[str] = None, explicit_app: Optional[App] = None, app_usage_attribution: Optional[AppUsageAttribution] = None, persistence_observer: Callable[[bool], None] | None = None, defer_memory_extraction: bool = False, defer_derived_effects: bool = False, derived_effects_observer: Callable[[Callable[[], None]], None] | None = None, derived_effects_disposition_observer: Callable[[DerivedEffectsDisposition], None] | None = None, *, client_projection: ClientProcessing | None = None, trigger: ProcessingTrigger = ProcessingTrigger.CAPTURE_END, user_kept: bool = False, restores_discarded: bool = False, speaker_receipt_observer: Callable[[bool], None] | None = None, smart_merge_refresh: tuple[int, str] | None = None, capture_group_refresh_fence: tuple[str, int, str] | None = None, recovery_transcript_decoded: bool = True, prior_relevance_decision: Mapping[str, Any] | None = None, created_webhook_observer: Callable[[Callable[[], None]], None] | None = None, first_party_only: bool = False, derived_effects_transcript_sha256: str | None = None, finalization_fence: tuple[str, int, int] | None = None, recovery_final_attempt: bool = True) -> Conversation`

`@v3_service.recording_short_path` `@_preserve_capture_on_budget_denial` `@funded_processing.scoped` `@spelling_context_run` `@conversation_scope`

Process using trigger policy and stored user-kept authority.

``first_party_only`` requests Omi notes; the derived-effects digest identifies
the transcript last used for memories, tasks and goal progress.

### `process_user_emotion(uid: str, language_code: str, conversation: Conversation, urls: List[str]) -> None`

### `process_user_expression_measurement_callback(provider: str, request_id: str, callback: HumeJobCallbackModel) -> None`

### `retrieve_in_progress_conversation(uid: str) -> Optional[Dict[str, Any]]`

## Internal functions

### `_flag_enabled(name: str, *, default: bool = False) -> bool`

### `_stored_meeting_lookup_enabled() -> bool`

### `_proposes_task_candidates(conversation: Any) -> bool`

Whether this conversation's action items become Candidates instead of tasks.

Desktop has a Suggested surface to review them on. Every other client — phone,
pendant, watch — has none, so a proposal there is invisible and expires unseen:
what the extractor admits is a task.

### `_get_structured(uid: str, language_code: str, conversation: Union[Conversation, CreateConversation, ExternalIntegrationCreateConversation], people: Optional[List[Person]] = None, conversation_id: Optional[str] = None, *, trigger: ProcessingTrigger = ProcessingTrigger.CAPTURE_END, user_kept: bool = False, live_recap: bool = False, summary_app_selected: bool = False, relevance_observer: Optional[Callable[[RelevanceDecision], None]] = None, recovery_transcript_decoded: bool = True, recovery_minimum_fallback_observer: Optional[Callable[[], None]] = None, llm_hashes: dict[str, str] | None = None, open_loop_out: Optional[dict[str, Any]] = None, meeting_context_override: Optional[CalendarMeetingContext | str] = None, finalization_fence: tuple[str, int, int] | None = None, revision_checkpoint: Optional[Callable[[str], None]] = None) -> Tuple[Structured, bool]`

`@spelling_context_run`

### `_get_conversation_obj(uid: str, structured: Structured, conversation: Union[Conversation, CreateConversation, ExternalIntegrationCreateConversation], conversation_id: Optional[str] = None, *, relevance_discarded: Optional[bool] = None, user_kept: bool = False) -> Conversation`

### `_parity_transcript_segments(conversation: Conversation) -> list[dict[str, Any]]`

### `_parity_accepted_memories(memories: List[MemoryDB]) -> list[dict[str, Any]]`

### `_sweep_owned_writer_mode(uid: str) -> Optional[str]`

Writer mode when a non-compatibility authority owns memory formation.

A ledger-cutover (or transitioning) user must not pay for eager
per-conversation extraction: writer admission would refuse the
compatibility write AFTER the model call was already spent, failing the
whole finalization, and the daily sweep owns those users' memory
formation. Only a positively-read non-compatibility mode is reported;
any control-state read failure returns None so the legacy eager path is
preserved.

### `_extract_memories(uid: str, conversation: Conversation) -> None`

### `_normalized_l1_subject_label(value: Optional[str]) -> str`

### `_source_scoped_l1_subject_id(*, source_id: str, kind: str, label: str) -> str`

### `_l1_subject_from_matched_segments(*, source_id: str, matched_segments: List[Any], owner_evidence: OwnerAttributionEvidence) -> Tuple[Optional[str], SubjectAttribution, str]`

### `_l1_quote_matched_segments(evidence_quotes: List[str], segments: List[Any]) -> List[Any]`

### `_legacy_l1_candidate_subject(*, source_id: str, about: str, speaker_label: Optional[str], evidence_quotes: List[str], user_name: Optional[str], segments: List[Any]) -> Tuple[Optional[str], SubjectAttribution, str]`

Resolve one L1 candidate without assigning the whole conversation's subject.

### `_l1_candidate_subject(*, source_id: str, about: str, speaker_label: Optional[str], evidence_quotes: List[str], user_name: Optional[str], segments: List[Any]) -> Tuple[Optional[str], SubjectAttribution, str]`

### `_l1_candidate_sensitivity_labels(candidate: Any) -> List[str]`

### `_normalized_l1_evidence_quote(value: str) -> str`

### `_grounded_l1_evidence_quotes(evidence_quotes: List[str], segments: List[Any]) -> List[str]`

Return quotes only when each has one unambiguous authoritative source segment.

### `_l1_owner_spoken_for_grounded_quotes(evidence_quotes: List[str], segments: List[Any]) -> bool`

Return true only when every grounded quote is spoken by the owner.

Subject resolution may conservatively fall back to ``about=user`` when a
transcript has a uniquely identified owner but no quote-bound speaker. That
is enough to scope a claim, but it is not evidence that the owner uttered
the source text. Source attribution therefore requires quote-level binding
to the owner's cluster.

### `_canonical_quote_ref(*, quote: str, source_id: str, segments: List[Any]) -> Dict[str, Any]`

### `_canonical_conversation_write_payload(memory: MemoryDB, *, source_id: str, evidence_quotes: List[str], subject_kind: str, sensitivity_labels: List[str], segments: List[Any]) -> Dict[str, Any]`

### `_canonical_extraction_unavailable(conversation: Conversation, source: Any, exc: Exception) -> ConversationMemoryExtractionResult`

The extractor never produced a batch, so this run has no verdict to apply.

``strict=True`` exists so a provider failure cannot be mistaken for "no
memories" and submit the empty replacement that would retract the source's
existing memories. Skipping the replacement achieves that on its own;
raising additionally cancels the caller's finalization, which also drops
that conversation's action items, goal progress, audio files and created
webhook — an outcome a timed-out LLM call has no standing to decide.

### `_rejected_memory_examples_for_l1(uid: str, *, db_client: Any) -> Tuple[str, ...]`

Fetch volatile owner feedback at the conversation orchestration boundary.

### `_extract_memories_canonical(uid: str, conversation: Conversation, *, db_client: Any, parity_capture: SurfaceParityCapture | None = None) -> ConversationMemoryExtractionResult`

Universal canonical extraction with one atomic source replacement.

### `_extract_memories_inner(uid: str, conversation: Conversation, *, parity_capture: SurfaceParityCapture | None = None) -> ConversationMemoryExtractionResult`

### `_transcript_artifact_ref(conversation: Conversation) -> Dict[str, Any]`

### `_write_action_items(uid: str, conversation: Conversation, trigger: Optional[ProcessingTrigger] = None)`

Preserve automatic-refresh tasks; use legacy replacement for all other processing.

### `_save_action_items(uid: str, conversation: Conversation, people: Sequence[Person] = (), trigger: Optional[ProcessingTrigger] = None)`

Persist a conversation's extracted action items.

Desktop conversations propose Candidates for its Suggested surface. Everywhere
else the conservative extraction prompt is the filter — it admits explicit
commands and the few real commitments, or nothing — and what it admits is
written as a task.

### `_update_personas_async(uid: str)`

### `_attach_client_projection(conversation: Conversation, client_projection: ClientProcessing | None) -> None`

Stamp a validated display projection on the server-authored conversation.

Called only after `_get_conversation_obj` so `_get_structured` never sees it.
The field is display-only: persist serialises it; no managed seam reads it.

### `_is_ingress_create(conversation: Union[Conversation, CreateConversation, ExternalIntegrationCreateConversation]) -> bool`

True iff this persist is creating the conversation document.

That is the only processor-adjacent write allowed to carry a projection:
no prior row exists, so this persist cannot last-writer-wins over a later
ingest mutation. An existing ``Conversation`` is a processor completing
work on a row that already exists — that persist must omit the field.
Bound to the same type check that selects ``create_*_conversation`` vs
``persist_processed_conversation`` so the two cannot drift. Existing-row
callers stamp via ``client_processing_mutation`` (from-segments, finalize).

### `_store_budget_waiting(uid, conversation, *, client_projection = None)`

### `_store_deferred_conversation(uid: str, conversation: Union[Conversation, CreateConversation, ExternalIntegrationCreateConversation], *, client_projection: ClientProcessing | None = None, trigger: ProcessingTrigger = ProcessingTrigger.CAPTURE_END, user_kept: bool = False) -> Conversation`

Persist a desktop conversation with a cheap (no-LLM) title and `deferred=True`, skipping
all enrichment. Mirrors the tail of process_conversation's persistence (cheap structured →
`_get_conversation_obj` → upsert) without any LLM / Pinecone / app work. The enrichment runs
later via the lazy trigger in `get_conversation_by_id`.

### `_normal_persist_payload(conversation: Conversation, *, clear_terminal_marker: bool) -> dict[str, Any]`

Generic persist dict for completed funded enrichment.

Always strips ``client_processing``. This is a processor result, not the
projection's owner: a long-running worker's in-memory snapshot must not
overwrite a later ingest mutation.

Successful explicit enrichment clears the durable no-effects marker,
including markers from the retired terminal policy. Unchosen budget-waiting
work returns before enrichment, so refresh and retry cannot grant consent.

``processing_state`` is the same distinction with the polarity reversed:
the modeled field's None default is omitted (never stamped), while a real
deserialized value — a ``local_pending`` minimum enriched after an upgrade
— is written back as an explicit None. Enrichment must clear the state
(the model promises it is absent on every enriched conversation), and
merge=True keeps an omitted key, so the explicit null is the only write
that lands the clear.

### `_calendar_overlap_retains_conversation(uid: str, started_at: Optional[datetime], finished_at: Optional[datetime]) -> bool`

Whether a non-declined calendar meeting overlaps [started_at, finished_at].

The discard override's only source of truth (SCA-381): stored meeting intent
in `users/{uid}/meetings` first (a cheap Firestore read, no provider
traffic), then a read-only Google Calendar lookup restricted to events the
user has not declined or cancelled. Fails closed to False on every error —
the override must never keep a conversation *because* a lookup failed, and
must never fail the conversation itself. No writes in this path.

### `_enrich_meeting_context(uid: str, conversation: Any) -> Optional[CalendarMeetingContext]`

Read identity context before summarization without mutating calendar providers.

Sources, best first — each merges only the participants the better sources did
not already supply, and any failure degrades to the next source rather than
failing the conversation:
  1. stored calendar-backed meeting (exact Redis mapping, else time overlap)
  2. `calendar_meeting_context` sent directly on the create request
  3. `calendar_meeting_context` carried by confirmed same-event capture-group
     members (the desktop meeting halves of this event)
  4. Google Calendar event overlapping the conversation window (read-only)
  5. stored on-device screen-derived meeting identity
  6. conferencing-window OCR already synced to the server (legacy fallback)

### `_is_funded_budget_denial(error)`

### `_preserve_capture_on_budget_denial(function)`

### `_send_important_conversation_notification_if_needed(uid: str, conversation: Conversation) -> None`

Send notification for long conversations (>30 minutes) that just completed.
Only sends once per conversation using Redis deduplication.
