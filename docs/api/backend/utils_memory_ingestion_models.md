# `utils.memory_ingestion.models`

<small>`utils/memory_ingestion/models.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory_ingestion/models.py)</small>

## class `StrictBaseModel(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`

## class `ModelConfig(StrictBaseModel)`

- **`extractor_model`** = `str`
- **`normalizer_model`** = `str | None`
- **`entity_linker_model`** = `str | None`
- **`conflict_resolver_model`** = `str | None`
- **`temperature`** = `float`
- **`max_output_tokens`** = `int | None`

## class `ThresholdConfig(StrictBaseModel)`

- **`duplicate_text_similarity`** = `float`
- **`low_quality_stt_confidence`** = `float`

## class `PolicyConfig(StrictBaseModel)`

- **`block_credentials`** = `bool`
- **`review_high_sensitivity`** = `bool`
- **`reject_ephemeral`** = `bool`

## class `RoutingConfig(StrictBaseModel)`

- **`auto_create_high_confidence`** = `bool`
- **`auto_create_medium_confidence`** = `bool`
- **`review_uncertain`** = `bool`
- **`review_low_confidence`** = `bool`
- **`review_sensitive`** = `bool`
- **`allow_supersession`** = `bool`
- **`allow_reviewed_supersession`** = `bool`
- **`allow_locked_supersession`** = `bool`
- **`route_tasks`** = `bool`

## class `OutputConfig(StrictBaseModel)`

- **`include_private_input_fingerprint`** = `bool`
- **`vector_namespace`** = `str`
- **`emit_diagnostic_triples_for_rejections`** = `bool`

## class `MemoryPipelineConfig(StrictBaseModel)`

- **`config_version`** = `str`
- **`pipeline_version`** = `str`
- **`ontology_version`** = `str`
- **`models`** = `ModelConfig`
- **`thresholds`** = `ThresholdConfig`
- **`policy`** = `PolicyConfig`
- **`routing`** = `RoutingConfig`
- **`output`** = `OutputConfig`

## class `SourceRef(StrictBaseModel)`

- **`conversation_id`** = `str | None`
- **`transcript_segment_id`** = `str | None`
- **`memory_id`** = `str | None`
- **`integration_id`** = `str | None`
- **`app_id`** = `str | None`
- **`document_id`** = `str | None`
- **`external_id`** = `str | None`
- **`fixture_id`** = `str | None`

## class `SourceStrength(str, Enum)`

Signal quality tier for extraction behavior modulation.

- **`HIGH`** = `'high'`
- **`MEDIUM`** = `'medium'`
- **`LOW`** = `'low'`
- **`UNKNOWN`** = `'unknown'`

## class `SourceTypeConfig(StrictBaseModel)`

Extensible per-source-type configuration for extraction behavior.

To add a new source type:
  1. Add the literal to SourceDescriptor.source_type
  2. Add an entry here (or accept UNKNOWN defaults)
  3. Zero other code changes needed — prompt receives guidance string automatically.

- **`strength`** = `SourceStrength`
- **`label`** = `str`
- **`confidence_cap`** = `float`
- **`requires_corroboration`** = `bool`
- **`default_empty_on_noise`** = `bool`
- **`guidance_notes`** = `str`
- **`REGISTRY`** = `ClassVar[dict[str, 'SourceTypeConfig']]`

## class `SourceDescriptor(StrictBaseModel)`

- **`source_type`** = `Literal['conversation', 'transcript', 'desktop_rewind', 'manual_note', 'integration', 'import', 'developer_api', 'benchmark_fixture', 'chat_exchange', 'voice_transcript', 'ocr_screenshot_text', 'ambient_voice']`
- **`source_id`** = `str`
- **`source_uri`** = `str | None`
- **`captured_at`** = `datetime | None`
- **`timezone`** = `str | None`
- **`language`** = `str | None`
- **`metadata`** = `dict[str, Any]`

## class `ActorDescriptor(StrictBaseModel)`

- **`user_id`** = `str | None`
- **`synthetic_user_id`** = `str | None`
- **`display_name`** = `str | None`
- **`known_aliases`** = `list[str]`
- **`locale`** = `str | None`

## class `SpeakerRef(StrictBaseModel)`

- **`speaker_id`** = `str | None`
- **`label`** = `str | None`
- **`is_actor_user`** = `bool | None`
- **`person_id`** = `str | None`
- **`confidence`** = `float | None`
- **`source`** = `Literal['diarization', 'user_labeled', 'integration', 'inferred', 'unknown']`

## class `EventQuality(StrictBaseModel)`

- **`stt_confidence`** = `float | None`
- **`diarization_confidence`** = `float | None`
- **`ocr_confidence`** = `float | None`
- **`extraction_source_confidence`** = `float | None`
- **`is_partial`** = `bool`
- **`quality_flags`** = `list[Literal['low_audio_quality', 'overlapping_speech', 'speaker_uncertain', 'ocr_noisy', 'truncated', 'translated', 'provider_duplicate', 'out_of_order', 'unknown']]`

## class `RawContextEvent(StrictBaseModel)`

- **`event_id`** = `str`
- **`event_type`** = `Literal['transcript_segment', 'conversation_summary', 'conversation_metadata', 'screen_ocr', 'app_event', 'manual_text', 'calendar_event', 'email_snippet', 'document_snippet', 'chat_message', 'task_event', 'other']`
- **`text`** = `str | None`
- **`structured_payload`** = `dict[str, Any]`
- **`start_at`** = `datetime | None`
- **`end_at`** = `datetime | None`
- **`order`** = `int | None`
- **`speaker`** = `SpeakerRef | None`
- **`source_ref`** = `SourceRef`
- **`quality`** = `EventQuality`
- **`visibility`** = `Literal['private', 'shared', 'public', 'unknown']`

## class `EntityRef(StrictBaseModel)`

- **`entity_id`** = `str | None`
- **`entity_type`** = `Literal['user', 'person', 'organization', 'project', 'product', 'place', 'event', 'task', 'concept', 'unknown']`
- **`canonical_name`** = `str | None`
- **`aliases`** = `list[str]`
- **`confidence`** = `ConfidenceLabel | None`

## class `EntitySnapshot(StrictBaseModel)`

- **`entity`** = `EntityRef`
- **`external_refs`** = `list[SourceRef]`
- **`attributes`** = `dict[str, Any]`
- **`merged_entity_ids`** = `list[str]`

## class `RelationshipSnapshot(StrictBaseModel)`

- **`relationship_id`** = `str | None`
- **`subject`** = `EntityRef`
- **`predicate`** = `str`
- **`object`** = `EntityRef`
- **`confidence`** = `ConfidenceLabel | None`
- **`source_refs`** = `list[SourceRef]`

## class `SpeakerProfileSnapshot(StrictBaseModel)`

- **`speaker_id`** = `str`
- **`person`** = `EntityRef | None`
- **`label`** = `str | None`
- **`confidence`** = `ConfidenceLabel | None`

## class `ExistingMemorySnapshot(StrictBaseModel)`

- **`memory_id`** = `str`
- **`text`** = `str`
- **`normalized_text`** = `str | None`
- **`kind`** = `str | None`
- **`status`** = `MemoryStatus`
- **`locked`** = `bool`
- **`reviewed`** = `bool`
- **`rejected`** = `bool`
- **`origin`** = `Literal['manual', 'auto', 'import', 'developer_api', 'unknown']`
- **`created_at`** = `datetime | None`
- **`updated_at`** = `datetime | None`
- **`invalid_at`** = `datetime | None`
- **`subject`** = `EntityRef | None`
- **`entities`** = `list[EntityRef]`
- **`event_frame_ids`** = `list[str]`
- **`source_refs`** = `list[SourceRef]`
- **`confidence`** = `ConfidenceLabel | None`
- **`uncertainty_reasons`** = `list[UncertaintyReason]`
- **`supersedes`** = `list[str]`
- **`superseded_by`** = `str | None`
- **`raw`** = `dict[str, Any]`

## class `UserStateSnapshot(StrictBaseModel)`

- **`snapshot_id`** = `str`
- **`snapshot_at`** = `datetime`
- **`active_memories`** = `list[ExistingMemorySnapshot]`
- **`inactive_memories`** = `list[ExistingMemorySnapshot]`
- **`rejected_memories`** = `list[ExistingMemorySnapshot]`
- **`reviewed_memories`** = `list[ExistingMemorySnapshot]`
- **`entities`** = `list[EntitySnapshot]`
- **`relationships`** = `list[RelationshipSnapshot]`
- **`speaker_profiles`** = `list[SpeakerProfileSnapshot]`
- **`user_profile`** = `dict[str, Any]`

## class `MemoryPipelineInput(StrictBaseModel)`

- **`schema_version`** = `Literal['memory_pipeline_input.v1']`
- **`run_id`** = `str`
- **`mode`** = `PipelineMode`
- **`source`** = `SourceDescriptor`
- **`actor`** = `ActorDescriptor | None`
- **`user_state`** = `UserStateSnapshot`
- **`raw_events`** = `list[RawContextEvent]`
- **`config`** = `MemoryPipelineConfig`

## class `TemporalScope(StrictBaseModel)`

- **`kind`** = `Literal['unknown', 'instant', 'range', 'recurring', 'habitual', 'open_ended', 'historical']`
- **`valid_at`** = `datetime | None`
- **`valid_from`** = `datetime | None`
- **`valid_until`** = `datetime | None`
- **`recurrence`** = `str | None`
- **`text`** = `str | None`

## class `Modality(StrictBaseModel)`

- **`kind`** = `Literal['asserted', 'desired', 'planned', 'considered', 'hypothetical', 'negated', 'past', 'uncertain']`
- **`text`** = `str | None`

## class `SensitivityClassification(StrictBaseModel)`

- **`level`** = `Literal['none', 'low', 'medium', 'high', 'blocked']`
- **`categories`** = `list[Literal['credential', 'api_key', 'password', 'financial_account', 'government_id', 'health', 'mental_health', 'biometric', 'precise_location', 'third_party_private_fact', 'work_confidential', 'minor', 'ordinary_personal_fact', 'ordinary_work_fact', 'none']]`
- **`auto_store_allowed`** = `bool`
- **`review_required`** = `bool`

## class `FrameObject(StrictBaseModel)`

- **`object_type`** = `Literal['entity', 'literal', 'date', 'time_range', 'quantity', 'structured', 'unknown']`
- **`value`** = `str | int | float | bool | dict[str, Any] | None`
- **`entity`** = `EntityRef | None`
- **`unit`** = `str | None`
- **`confidence`** = `ConfidenceLabel | None`

## class `EvidenceSpan(StrictBaseModel)`

- **`evidence_id`** = `str`
- **`source_event_id`** = `str`
- **`source_ref`** = `SourceRef`
- **`quote`** = `str | None`
- **`char_start`** = `int | None`
- **`char_end`** = `int | None`
- **`start_at`** = `datetime | None`
- **`end_at`** = `datetime | None`
- **`speaker`** = `SpeakerRef | None`

## class `CandidateEntityMention(StrictBaseModel)`

- **`surface`** = `str`
- **`type_hint`** = `str | None`
- **`normalized_entity_id`** = `str | None`
- **`confidence`** = `ConfidenceLabel`

## class `CandidateEvidenceSpan(StrictBaseModel)`

- **`source_event_id`** = `str`
- **`source_ref`** = `SourceRef`
- **`quote`** = `str | None`
- **`speaker`** = `SpeakerRef | None`
- **`char_start`** = `int | None`
- **`char_end`** = `int | None`
- **`source_unit_id`** = `str | None`
- **`start_sec`** = `float | None`
- **`end_sec`** = `float | None`
- **`ocr_block_id`** = `str | None`
- **`bbox`** = `list[float | int] | None`
- **`ocr_confidence`** = `float | None`

## class `WorkingMemoryArtifactRef(StrictBaseModel)`

- **`kind`** = `Literal['time_span', 'char_span', 'screen_region', 'event', 'document', 'unknown']`
- **`value`** = `dict[str, Any]`

## class `WorkingMemoryEvidence(StrictBaseModel)`

Source-backed evidence object for realtime L1 working memory.

This is source evidence, not generated memory text. Speaker labels are
source/session-local; L2 owns any stable identity resolution.

- **`evidence_id`** = `str`
- **`source_id`** = `str`
- **`source_unit_id`** = `str | None`
- **`artifact_ref`** = `WorkingMemoryArtifactRef`
- **`quote`** = `str`
- **`source_type`** = `WorkingMemorySourceType`
- **`source_signal`** = `WorkingMemorySourceSignal`
- **`source_speaker_label`** = `str | None`
- **`speaker_scope`** = `Literal['session-local', 'source-local', 'not_applicable']`
- **`extractor_id`** = `str`
- **`extractor_version`** = `str | None`
- **`capture_confidence`** = `ConfidenceLabel`
- **`independence_group`** = `str | None`
- **`redaction_status`** = `Literal['active', 'tombstoned', 'security_hidden']`

## class `WorkingMemoryCandidate(StrictBaseModel)`

V15 L1 working-memory candidate.

L1 candidates are broad, natural-language, and immediately retrievable with
status attached. They are not durable memories: L2 owns stable IDs, durable
active/reject decisions, dedup, supersession, and temporal validity.

- **`schema_version`** = `Literal['working_memory_candidate.v1']`
- **`candidate_id`** = `str`
- **`user_id`** = `str`
- **`session_id`** = `str`
- **`source_id`** = `str`
- **`source_type`** = `WorkingMemorySourceType`
- **`created_at`** = `datetime | None`
- **`observed_at_range`** = `dict[str, datetime | None] | None`
- **`candidate_text`** = `str`
- **`subject_scope`** = `WorkingMemorySubjectScope`
- **`subject_entity_id`** = `str | None`
- **`subject_evidence_type`** = `WorkingMemorySubjectEvidenceType`
- **`actor_role`** = `WorkingMemoryActorRole`
- **`speaker_identity_claim`** = `str | None`
- **`evidence`** = `list[WorkingMemoryEvidence]`
- **`source_refs`** = `list[str]`
- **`evidence_quotes`** = `list[str]`
- **`evidence_spans`** = `list[dict[str, Any]]`
- **`capture_confidence`** = `ConfidenceLabel`
- **`candidate_kind_hint`** = `WorkingMemoryKindHint`
- **`risk_flags`** = `list[str]`
- **`route_hint`** = `WorkingMemoryRouteHint`
- **`allowed_use`** = `WorkingMemoryAllowedUse`
- **`extractor_id`** = `str`
- **`extractor_version`** = `str | None`

### `validate_working_memory_contract(self) -> 'WorkingMemoryCandidate'`

`@model_validator(mode='after')`

## class `LiberalMemoryCandidate(StrictBaseModel)`

High-recall L1 memory candidate.

Liberal candidates are intentionally natural-language and source-grounded.
They are not final memories: they do not need canonical entity IDs, a fixed
predicate, or an active/review/reject decision. L2 owns those decisions.

- **`schema_version`** = `Literal['liberal_memory_candidate.v1']`
- **`candidate_id`** = `str`
- **`candidate_text`** = `str`
- **`source_type`** = `str`
- **`source_example_id`** = `str | None`
- **`source_unit_ids`** = `list[str]`
- **`source_artifact_ids`** = `list[str]`
- **`source_chunk_ids`** = `list[str]`
- **`evidence_spans`** = `list[CandidateEvidenceSpan]`
- **`raw_quotes`** = `list[str]`
- **`speaker_or_actor_attribution`** = `str | None`
- **`attribution_confidence`** = `ConfidenceLabel`
- **`candidate_kind_hint`** = `str | None`
- **`predicate_hint`** = `str | None`
- **`subject_mention`** = `str | None`
- **`entity_mentions`** = `list[CandidateEntityMention]`
- **`time_qualifiers`** = `list[str]`
- **`risk_flags`** = `list[str]`
- **`confidence`** = `ConfidenceLabel`
- **`extractor_id`** = `str`
- **`prompt_version`** = `str | None`
- **`extraction_notes`** = `list[str]`

## class `CandidateClaim(StrictBaseModel)`

- **`candidate_id`** = `str`
- **`source_type`** = `str`
- **`source_id`** = `str`
- **`route_id`** = `str | None`
- **`speaker_or_actor_attribution`** = `str | None`
- **`raw_claim`** = `str`
- **`predicate_hint`** = `str | None`
- **`subject_mention`** = `str | None`
- **`object_mentions`** = `list[str]`
- **`qualifier_mentions`** = `list[str]`
- **`entity_mentions`** = `list[CandidateEntityMention]`
- **`evidence_spans`** = `list[CandidateEvidenceSpan]`
- **`risk_flags`** = `list[str]`
- **`confidence`** = `ConfidenceLabel`
- **`extraction_notes`** = `list[str]`

## class `ExtractionMetadata(StrictBaseModel)`

- **`extractor`** = `str`
- **`model`** = `str | None`
- **`prompt_version`** = `str | None`
- **`source_block_id`** = `str | None`
- **`notes`** = `list[str]`

## class `MemoryEventFrame(StrictBaseModel)`

- **`frame_id`** = `str | None`
- **`frame_type`** = `Literal['personal_fact', 'preference', 'relationship', 'goal', 'routine', 'constraint', 'decision', 'project_fact', 'skill', 'interest', 'life_event', 'task', 'task_candidate', 'sensitive_candidate', 'non_memory']`
- **`subject`** = `EntityRef`
- **`predicate`** = `str`
- **`object`** = `FrameObject | None`
- **`arguments`** = `dict[str, FrameObject]`
- **`canonical_text`** = `str`
- **`original_text`** = `str | None`
- **`temporal`** = `TemporalScope`
- **`modality`** = `Modality`
- **`polarity`** = `Literal['positive', 'negative', 'neutral']`
- **`durability`** = `DurabilityLabel`
- **`sensitivity`** = `SensitivityClassification`
- **`scope`** = `Literal['global', 'project', 'person', 'conversation', 'episode', 'unknown']`
- **`scope_ref`** = `EntityRef | SourceRef | None`
- **`importance`** = `Literal['critical', 'high', 'medium', 'low']`
- **`evidence`** = `list[EvidenceSpan]`
- **`source_event_ids`** = `list[str]`
- **`confidence`** = `ConfidenceLabel`
- **`uncertainty_reasons`** = `list[UncertaintyReason]`
- **`extraction`** = `ExtractionMetadata`
- **`normalized_from_frame_ids`** = `list[str]`
- **`duplicate_of_frame_id`** = `str | None`

## class `DerivedTriple(StrictBaseModel)`

- **`triple_id`** = `str`
- **`source_frame_id`** = `str`
- **`subject`** = `EntityRef`
- **`predicate`** = `str`
- **`object`** = `FrameObject`
- **`valid_at`** = `datetime | None`
- **`valid_until`** = `datetime | None`
- **`asserted_at`** = `datetime | None`
- **`confidence`** = `ConfidenceLabel`
- **`uncertainty_reasons`** = `list[UncertaintyReason]`
- **`evidence`** = `list[EvidenceSpan]`

## class `MutationPrecondition(StrictBaseModel)`

- **`target_type`** = `Literal['memory', 'entity', 'relationship']`
- **`target_id`** = `str`
- **`expected_updated_at`** = `datetime | None`
- **`expected_invalid_at`** = `datetime | None`
- **`expected_status`** = `str | None`
- **`expected_locked`** = `bool | None`

## class `MemoryDecision(StrictBaseModel)`

- **`decision_id`** = `str`
- **`frame_id`** = `str`
- **`action`** = `Literal['create_memory', 'update_memory', 'supersede_memory', 'merge_duplicate', 'attach_evidence', 'route_to_review', 'route_to_task', 'reject_noop', 'reject_low_value', 'reject_ephemeral', 'reject_duplicate', 'reject_matches_rejected', 'reject_secret', 'reject_policy', 'reject_unsupported_inference']`
- **`target_memory_ids`** = `list[str]`
- **`target_entity_ids`** = `list[str]`
- **`final_memory_text`** = `str | None`
- **`rationale`** = `str`
- **`confidence`** = `ConfidenceLabel`
- **`uncertainty_reasons`** = `list[UncertaintyReason]`
- **`preconditions`** = `list[MutationPrecondition]`

## class `FrameResolution(StrictBaseModel)`

- **`frame_id`** = `str`
- **`status`** = `Literal['decisioned', 'merged', 'dropped']`
- **`decision_id`** = `str | None`
- **`merged_into_frame_id`** = `str | None`
- **`rationale`** = `str`

## class `CreateMemoryMutation(StrictBaseModel)`

- **`mutation_id`** = `str`
- **`decision_id`** = `str`
- **`frame_id`** = `str`
- **`memory_id`** = `str`
- **`text`** = `str`
- **`kind`** = `str`
- **`subject`** = `EntityRef`
- **`entities`** = `list[EntityRef]`
- **`status`** = `Literal['active', 'review']`
- **`confidence`** = `ConfidenceLabel`
- **`uncertainty_reasons`** = `list[UncertaintyReason]`
- **`source_refs`** = `list[SourceRef]`
- **`evidence`** = `list[EvidenceSpan]`
- **`event_frame_ids`** = `list[str]`
- **`ontology_version`** = `str`
- **`created_at`** = `datetime | None`

## class `UpdateMemoryMutation(StrictBaseModel)`

- **`mutation_id`** = `str`
- **`decision_id`** = `str`
- **`frame_id`** = `str`
- **`memory_id`** = `str`
- **`new_text`** = `str | None`
- **`add_entities`** = `list[EntityRef]`
- **`add_source_refs`** = `list[SourceRef]`
- **`add_evidence`** = `list[EvidenceSpan]`
- **`add_event_frame_ids`** = `list[str]`
- **`confidence`** = `ConfidenceLabel`
- **`uncertainty_reasons`** = `list[UncertaintyReason]`
- **`preconditions`** = `list[MutationPrecondition]`

## class `InvalidateMemoryMutation(StrictBaseModel)`

- **`mutation_id`** = `str`
- **`decision_id`** = `str`
- **`frame_id`** = `str`
- **`memory_id`** = `str`
- **`reason`** = `Literal['superseded', 'contradicted', 'merged', 'user_rejected', 'stale']`
- **`superseded_by_memory_id`** = `str | None`
- **`invalid_at`** = `datetime | None`
- **`preconditions`** = `list[MutationPrecondition]`

## class `EvidenceLinkMutation(StrictBaseModel)`

- **`mutation_id`** = `str`
- **`decision_id`** = `str`
- **`frame_id`** = `str`
- **`memory_id`** = `str`
- **`evidence`** = `list[EvidenceSpan]`
- **`source_refs`** = `list[SourceRef]`
- **`preconditions`** = `list[MutationPrecondition]`

## class `ReviewItemMutation(StrictBaseModel)`

- **`mutation_id`** = `str`
- **`decision_id`** = `str`
- **`frame_id`** = `str`
- **`review_id`** = `str`

## class `TaskRouteMutation(StrictBaseModel)`

- **`mutation_id`** = `str`
- **`decision_id`** = `str`
- **`frame_id`** = `str`
- **`task_text`** = `str`
- **`source_refs`** = `list[SourceRef]`

## class `MemoryMutationPlan(StrictBaseModel)`

- **`plan_id`** = `str`
- **`creates`** = `list[CreateMemoryMutation]`
- **`updates`** = `list[UpdateMemoryMutation]`
- **`invalidations`** = `list[InvalidateMemoryMutation]`
- **`evidence_links`** = `list[EvidenceLinkMutation]`
- **`review_upserts`** = `list[ReviewItemMutation]`
- **`task_routes`** = `list[TaskRouteMutation]`

## class `VectorUpsert(StrictBaseModel)`

- **`vector_id`** = `str`
- **`namespace`** = `str`
- **`source_type`** = `Literal['memory', 'conversation', 'entity', 'relationship']`
- **`source_id`** = `str`
- **`text`** = `str`
- **`metadata`** = `dict[str, Any]`

## class `VectorDelete(StrictBaseModel)`

- **`vector_id`** = `str | None`
- **`namespace`** = `str`
- **`source_type`** = `Literal['memory', 'conversation', 'entity', 'relationship']`
- **`source_id`** = `str`
- **`reason`** = `Literal['superseded', 'updated', 'invalidated', 'rejected', 'deleted']`

## class `VectorMutationPlan(StrictBaseModel)`

- **`upserts`** = `list[VectorUpsert]`
- **`deletes`** = `list[VectorDelete]`

## class `EntityOperation(StrictBaseModel)`

- **`op_id`** = `str`
- **`action`** = `Literal['create_entity', 'update_entity', 'merge_entities', 'no_op']`
- **`entity`** = `EntityRef`
- **`target_entity_ids`** = `list[str]`
- **`evidence`** = `list[EvidenceSpan]`
- **`confidence`** = `ConfidenceLabel`
- **`uncertainty_reasons`** = `list[UncertaintyReason]`

## class `RelationshipOperation(StrictBaseModel)`

- **`op_id`** = `str`
- **`action`** = `Literal['create_relationship', 'update_relationship', 'invalidate_relationship', 'no_op']`
- **`subject`** = `EntityRef`
- **`predicate`** = `str`
- **`object`** = `FrameObject`
- **`source_frame_id`** = `str`
- **`evidence`** = `list[EvidenceSpan]`
- **`confidence`** = `ConfidenceLabel`

## class `ReviewItem(StrictBaseModel)`

- **`review_id`** = `str`
- **`frame_id`** = `str`
- **`decision_id`** = `str`
- **`proposed_memory_text`** = `str | None`
- **`reason`** = `Literal['low_confidence', 'subject_ambiguous', 'speaker_uncertain', 'sensitive_requires_review', 'conflicts_with_locked_memory', 'conflicts_with_reviewed_memory', 'entity_ambiguous', 'high_impact_update', 'other']`
- **`uncertainty_reasons`** = `list[UncertaintyReason]`
- **`evidence`** = `list[EvidenceSpan]`

## class `RejectedItem(StrictBaseModel)`

- **`rejected_id`** = `str`
- **`frame_id`** = `str`
- **`decision_id`** = `str`
- **`reason`** = `Literal['not_memory_worthy', 'ephemeral', 'duplicate', 'matches_rejected_memory', 'secret_or_credential', 'policy_blocked', 'unsupported_inference', 'low_quality_source', 'task_not_memory', 'other']`
- **`rationale`** = `str`

## class `RedactionRecord(StrictBaseModel)`

- **`redaction_id`** = `str`
- **`source_event_id`** = `str`
- **`category`** = `Literal['api_key', 'password', 'private_key', 'token', 'cookie', 'database_url', 'one_time_code', 'unknown_secret']`
- **`placeholder`** = `str`
- **`char_start`** = `int | None`
- **`char_end`** = `int | None`
- **`payload_path`** = `str | None`
- **`value_hash`** = `str | None`

## class `DroppedArtifactRecord(StrictBaseModel)`

- **`dropped_id`** = `str`
- **`source_event_id`** = `str`
- **`reason`** = `Literal['secret']`
- **`categories`** = `list[Literal['api_key', 'password', 'private_key', 'token', 'cookie', 'database_url', 'one_time_code', 'unknown_secret']]`
- **`artifact_dropped`** = `bool`
- **`source_type`** = `str | None`
- **`source_id`** = `str | None`
- **`app_id`** = `str | None`
- **`timestamp`** = `datetime | None`

## class `StageTrace(StrictBaseModel)`

- **`stage_name`** = `str`
- **`status`** = `Literal['ok', 'partial', 'failed']`
- **`started_at`** = `datetime`
- **`finished_at`** = `datetime`
- **`input_count`** = `int | None`
- **`output_count`** = `int | None`
- **`notes`** = `list[str]`

## class `PromptCallRef(StrictBaseModel)`

- **`call_id`** = `str`
- **`stage_name`** = `str`
- **`model`** = `str`
- **`prompt_version`** = `str | None`
- **`input_fingerprint`** = `str | None`
- **`output_fingerprint`** = `str | None`

## class `LintResult(StrictBaseModel)`

- **`lint_id`** = `str`
- **`severity`** = `Literal['warning', 'error']`
- **`code`** = `str`
- **`message`** = `str`
- **`frame_id`** = `str | None`
- **`decision_id`** = `str | None`
- **`mutation_id`** = `str | None`

## class `AuditTrace(StrictBaseModel)`

- **`trace_id`** = `str`
- **`run_id`** = `str`
- **`stage_traces`** = `list[StageTrace]`
- **`redactions`** = `list[RedactionRecord]`
- **`dropped_artifacts`** = `list[DroppedArtifactRecord]`
- **`prompt_call_refs`** = `list[PromptCallRef]`
- **`lint_results`** = `list[LintResult]`

## class `PipelineStats(StrictBaseModel)`

- **`raw_event_count`** = `int`
- **`redaction_count`** = `int`
- **`dropped_artifact_count`** = `int`
- **`event_frame_count`** = `int`
- **`decision_count`** = `int`
- **`derived_triple_count`** = `int`
- **`create_count`** = `int`
- **`review_count`** = `int`
- **`rejected_count`** = `int`
- **`vector_upsert_count`** = `int`
- **`vector_delete_count`** = `int`

## class `PipelineError(StrictBaseModel)`

- **`error_id`** = `str`
- **`stage_name`** = `str`
- **`severity`** = `Literal['warning', 'error', 'fatal']`
- **`code`** = `str`
- **`message`** = `str`
- **`frame_id`** = `str | None`
- **`source_event_id`** = `str | None`

## class `ModelManifest(StrictBaseModel)`

- **`extractor_model`** = `str`
- **`normalizer_model`** = `str | None`
- **`entity_linker_model`** = `str | None`
- **`conflict_resolver_model`** = `str | None`
- **`embedding_model`** = `str | None`
- **`provider_versions`** = `dict[str, str]`
- **`prompt_versions`** = `dict[str, str]`

## class `MemoryPipelineOutput(StrictBaseModel)`

- **`schema_version`** = `Literal['memory_pipeline_output']`
- **`run_id`** = `str`
- **`mode`** = `PipelineMode`
- **`status`** = `Literal['ok', 'partial', 'failed']`
- **`input_fingerprint`** = `str`
- **`private_input_fingerprint`** = `str | None`
- **`pipeline_version`** = `str`
- **`ontology_version`** = `str`
- **`config_version`** = `str`
- **`model_manifest`** = `ModelManifest`
- **`event_frames`** = `list[MemoryEventFrame]`
- **`candidates`** = `list[CandidateClaim]`
- **`liberal_candidates`** = `list[LiberalMemoryCandidate]`
- **`frame_resolutions`** = `list[FrameResolution]`
- **`derived_triples`** = `list[DerivedTriple]`
- **`decisions`** = `list[MemoryDecision]`
- **`entity_ops`** = `list[EntityOperation]`
- **`relationship_ops`** = `list[RelationshipOperation]`
- **`mutation_plan`** = `MemoryMutationPlan`
- **`vector_plan`** = `VectorMutationPlan`
- **`review_items`** = `list[ReviewItem]`
- **`rejected_items`** = `list[RejectedItem]`
- **`audit`** = `AuditTrace`
- **`stats`** = `PipelineStats`
- **`errors`** = `list[PipelineError]`

### `reject_benchmark_label_leakage(self)`

`@model_validator(mode='after')`

## Internal functions

### `_build_source_type_registry() -> dict[str, SourceTypeConfig]`
