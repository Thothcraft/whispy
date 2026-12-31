# `utils.memory_ingestion.pipeline`

<small>`utils/memory_ingestion/pipeline.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory_ingestion/pipeline.py)</small>

**`_FILLER_WORDS`** = `frozenset({'uh', 'um', 'uhh', 'umm', 'er', 'erm', 'like', 'yeah', 'yep', 'yah', 'yup', 'yes', 'ok', 'okay', 'okayyy', 'y`

**`_MIN_SIGNAL_DENSITY`** = `2.0`


## class `Clock(Protocol)`

### `now(self) -> datetime`

## class `UtcClock`

### `now(self) -> datetime`

## class `MemoryModelClient(Protocol)`

### `async extract_frames(self, *, pipeline_input: MemoryPipelineInput, events: list[RawContextEvent], input_fingerprint: str, id_factory: StableIdFactory) -> list[MemoryEventFrame]`

### `manifest(self, pipeline_input: MemoryPipelineInput) -> ModelManifest`

## class `StubMemoryModelClient`

### `async extract_frames(self, *, pipeline_input: MemoryPipelineInput, events: list[RawContextEvent], input_fingerprint: str, id_factory: StableIdFactory) -> list[MemoryEventFrame]`

### `manifest(self, pipeline_input: MemoryPipelineInput) -> ModelManifest`

## class `CoreMemoryPipeline`

### `__init__(self, *, model_client: MemoryModelClient | None = None, clock: Clock | None = None, private_fingerprint_key: str | None = None)`

### `async run(self, pipeline_input: MemoryPipelineInput) -> MemoryPipelineOutput`

**Internal methods**

### `_redact_input(self, pipeline_input: MemoryPipelineInput, id_factory: StableIdFactory) -> tuple[MemoryPipelineInput, list[RedactionRecord], list[DroppedArtifactRecord]]`

## Internal functions

### `_compute_signal_density(pipeline_input: MemoryPipelineInput) -> float`

Return average non-filler word count across all text-bearing events.

A low value indicates noise, chitchat, or filler-heavy transcript turns
that are unlikely to yield useful memories.  Returns 0.0 when there are
no text events.

### `_has_direct_memory_signal(pipeline_input: MemoryPipelineInput) -> bool`

Allow terse but explicit memory statements through density gating.

i11 expansion: original patterns covered only preference/fact language.
Added plan/travel predicates (going to, flying to) and third-party facts
(X lives in, X is going to) — these are high-signal memory statements
regardless of word count.

### `_validate_input(pipeline_input: MemoryPipelineInput) -> None`

### `_input_fingerprint(pipeline_input: MemoryPipelineInput) -> str`

### `_candidate_attribution(frame: MemoryEventFrame, pipeline_input: MemoryPipelineInput) -> str`

### `_candidate_mentions_from_frame(frame: MemoryEventFrame) -> list[CandidateEntityMention]`

### `_candidates_from_frames(frames: list[MemoryEventFrame], pipeline_input: MemoryPipelineInput, id_factory: StableIdFactory) -> list[CandidateClaim]`

### `_failed_output(pipeline_input: MemoryPipelineInput, errors: list[PipelineError], stage_traces: list[StageTrace], manifest: ModelManifest, now: datetime) -> MemoryPipelineOutput`

### `_stage_trace(stage_name: str, started_at: datetime, finished_at: datetime, *, status: str = 'ok', input_count: int | None = None, output_count: int | None = None, notes: list[str] | None = None) -> StageTrace`

### `_frames_from_structured_payload(event: RawContextEvent, actor: ActorDescriptor | None) -> list[MemoryEventFrame]`

### `_heuristic_frames_from_text(event: RawContextEvent, actor: ActorDescriptor | None) -> list[MemoryEventFrame]`

### `_actor_subject(actor: ActorDescriptor | None) -> EntityRef`

### `_canonical_text(predicate: str, object_value: str) -> str`

Return concise object term (entity name + relation), not a prose sentence.

Target: avg ≤30 chars.  Format matches gold-standard concise terms so
string-similarity scoring in the benchmark does not penalise valid facts.

### `_evidence_for_event(event: RawContextEvent, index: int, quote: str | None = None) -> EvidenceSpan`

### `_frame_id(frame: MemoryEventFrame, input_fingerprint: str, ontology_version: str, id_factory: StableIdFactory) -> str`

### `_positive_secret_signals(redactions: list[RedactionRecord], pipeline_input: MemoryPipelineInput, id_factory: StableIdFactory) -> tuple[list[MemoryEventFrame], list[MemoryDecision], list[FrameResolution], list[RejectedItem]]`

### `_dedupe_frames(frames: list[MemoryEventFrame], id_factory: StableIdFactory) -> list[MemoryEventFrame]`

### `_decide_frames(frames: list[MemoryEventFrame], existing_decisions: list[MemoryDecision], existing_resolutions: list[FrameResolution], user_state: UserStateSnapshot, routing: RoutingConfig, id_factory: StableIdFactory) -> tuple[list[MemoryDecision], list[FrameResolution]]`

### `_decision_for_frame(frame: MemoryEventFrame, active_memories: list[ExistingMemorySnapshot], rejected_memories: list[ExistingMemorySnapshot], routing: RoutingConfig, id_factory: StableIdFactory) -> MemoryDecision`

### `_find_matching_memory(frame: MemoryEventFrame, memories: list[ExistingMemorySnapshot]) -> ExistingMemorySnapshot | None`

### `_memory_texts_match(left: str, right: str) -> bool`

### `_find_conflicting_memory(frame: MemoryEventFrame, memories: list[ExistingMemorySnapshot]) -> ExistingMemorySnapshot | None`

### `_should_reject_unsupported_frame(frame: MemoryEventFrame) -> bool`

Reject low-confidence extraction artifacts that have no safe review value.

Review queues are for plausible but uncertain memories.  Weak-evidence or
meta-commentary frames with low confidence are better rejected so they cannot
later become active memories through review-store shortcuts.  Recall recovery
exception: a first-person/actor-backed claim demoted only for inference or
temporal uncertainty is still useful review material, so keep it reviewable.

### `_has_self_report_evidence(frame: MemoryEventFrame) -> bool`

### `_is_self_report_speaker_uncertain_frame(frame: MemoryEventFrame) -> bool`

### `_is_idle_speculation_frame(frame: MemoryEventFrame) -> bool`

Detect idle daydreaming vs active evaluation.

Active evaluation (KEEP for extraction):
  - "I'm comparing Deepgram vs AssemblyAI for our transcript pipeline"
  - "We're considering Linear — ran a 2-week trial last month"
  - "Might switch to Raycast; the API looks cleaner than Alfred"

Idle speculation (ROUTE TO REVIEW, not auto-accept):
  - "I might try LangGraph someday"
  - "Could give Rust a shot at some point"
  - "Thinking about learning Blender"

Heuristic: idle speculation uses considering_using predicate with
speculation keywords but lacks ANY evaluation context keywords
(comparison, trial, timeline, criteria, cost, team discussion).

### `_normalized_text(text: str) -> str`

### `_compile_triples(frames: list[MemoryEventFrame], decisions: list[MemoryDecision], include_diagnostic_rejections: bool, id_factory: StableIdFactory) -> tuple[list[DerivedTriple], list[RelationshipOperation]]`

### `_triple_object_text(obj: FrameObject) -> str`

Return a comparable text representation of a triple object for ranking.

### `_triple_canonical(triple: DerivedTriple) -> str`

Build a canonical string for near-duplicate comparison.

### `_dedupe_triples(triples: list[DerivedTriple]) -> list[DerivedTriple]`

Deduplicate derived triples across the whole run.

Three-pass strategy:
  Pass 1: Within same (subject, predicate, source_frame_id), keep the
          shortest / highest-confidence rendering.  This collapses
          paraphrases the LLM emitted in a single extraction chunk.
  Pass 2: Cross-frame dedup by normalized (subject, predicate, object)
          to suppress repeated LLM paraphrases across adjacent chunks.
  Pass 3: Near-duplicate suppression via edit-distance < 5 on canonical
          form, catching typos and minor rephrases that eluded Pass 2.

### `_compile_mutations(frames: list[MemoryEventFrame], decisions: list[MemoryDecision], existing_rejections: list[RejectedItem], pipeline_input: MemoryPipelineInput, id_factory: StableIdFactory, now: datetime) -> tuple[MemoryMutationPlan, VectorMutationPlan, list[ReviewItem], list[RejectedItem]]`

### `_source_refs_for_frame(frame: MemoryEventFrame) -> list[SourceRef]`

### `_entities_for_frame(frame: MemoryEventFrame) -> list[EntityRef]`

### `_memory_kind(frame_type: str) -> str`

### `_review_reason(frame: MemoryEventFrame, decision: MemoryDecision) -> Literal['low_confidence', 'subject_ambiguous', 'speaker_uncertain', 'sensitive_requires_review', 'conflicts_with_locked_memory', 'conflicts_with_reviewed_memory', 'entity_ambiguous', 'high_impact_update', 'other']`

### `_rejected_reason(action: str) -> Literal['not_memory_worthy', 'ephemeral', 'duplicate', 'matches_rejected_memory', 'secret_or_credential', 'policy_blocked', 'unsupported_inference', 'low_quality_source', 'task_not_memory', 'other']`

### `_compile_entity_ops(frames: list[MemoryEventFrame], id_factory: StableIdFactory) -> list[EntityOperation]`
