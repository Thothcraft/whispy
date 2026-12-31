# `utils.memory_ingestion.adapters.production_like_model`

<small>`utils/memory_ingestion/adapters/production_like_model.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory_ingestion/adapters/production_like_model.py)</small>

**`_VOICE_RECALL_EXTRA_GUIDANCE`** = `"\nV8 voice_recall_v1 route: selected spans were chosen for claim density. Extract durable facts from task/project/actio`

**`_KNOWN_UNCERTAINTY_REASONS`** = `{'speaker_uncertain', 'inferred_not_stated', 'temporal_scope_unclear', 'low_quality_transcript', 'subject_ambiguous', 'c`

**`_UNCERTAINTY_REASON_ALIASES`** = `{'ambiguous_subject': 'subject_ambiguous', 'possible_duplicate': 'duplicate_near_match'}`

**`_FIRST_PERSON_RE`** = `re.compile("\\b(i|i['’]m|i['’]ve|i['’]d|i['’]ll|me|my|mine|we|we['’]re|we['’]ve|we['’]d|we['’]ll|our|ours)\\b")`

**`_EVIDENCE_STOPWORDS`** = `{'a', 'about', 'an', 'and', 'are', 'at', 'for', 'from', 'has', 'have', 'her', 'his', 'i', 'in', 'is', 'it', 'me', 'my', `


## class `ProductionLikeMemory(BaseModel)`

- **`content`** = `str`
- **`quote_anchor`** = `str | None`
- **`category`** = `str`
- **`tags`** = `list[str]`
- **`visibility`** = `str`
- **`headline`** = `str | None`
- **`predicate`** = `str | None`
- **`arguments`** = `dict[str, object]`
- **`subject_entity_id`** = `str | None`
- **`subject_attribution`** = `str | None`
- **`object_entity_ids`** = `list[str]`
- **`qualifiers`** = `dict[str, object]`
- **`capture_confidence`** = `float | None`
- **`veracity`** = `float | None`
- **`uncertainty_reasons`** = `list[str]`
- **`durability`** = `str | None`

## class `ProductionLikeMemories(BaseModel)`

- **`facts`** = `list[ProductionLikeMemory]`

## class `HighRecallProductionLikeMemories(BaseModel)`

- **`facts`** = `list[ProductionLikeMemory]`

## class `TypedProductionLikeMemory(ProductionLikeMemory)`

Typed proposition variant; field descriptions steer the structured output.

- **`subject_entity_id`** = `str | None`
- **`predicate`** = `str | None`
- **`arguments`** = `dict[str, object]`
- **`subject_attribution`** = `str | None`
- **`uncertainty_reasons`** = `list[str]`

## class `TypedProductionLikeMemories(BaseModel)`

- **`facts`** = `list[TypedProductionLikeMemory]`

## class `VoiceRecallTypedProductionLikeMemories(BaseModel)`

- **`facts`** = `list[TypedProductionLikeMemory]`

## class `ProductionLikeMemoryModelClient(MemoryModelClient)`

Runs Omi's current production memory extractor, then maps results into frames.

This intentionally keeps durable application out of the core pipeline. It reuses the
current production prompt/model with caller-provided user state instead of fetching
Firestore state or writing usage telemetry.

### `__init__(self, *, max_events_per_call: int = 250, high_recall: bool = False, typed: bool = False, trace_sink: Callable[[dict[str, Any]], None] | None = None, source_route_config: dict[str, str] | None = None)`

### `clear_trace_events(self) -> None`

### `async extract_frames(self, *, pipeline_input: MemoryPipelineInput, events: list[RawContextEvent], input_fingerprint: str, id_factory: StableIdFactory) -> list[MemoryEventFrame]`

### `manifest(self, pipeline_input: MemoryPipelineInput) -> ModelManifest`

**Internal methods**

### `_emit_trace(self, event: dict[str, Any]) -> None`

### `_prompt_version(self) -> str`

### `_extraction_notes(self) -> list[str]`

## class `_CalibrationResult(TypedDict)` *(internal)*

- **`confidence`** = `str`
- **`uncertainty_reasons`** = `list[str]`
- **`sensitivity`** = `SensitivityClassification`

## Internal functions

### `_model_dump(obj: Any) -> Any`

Best-effort JSONable dump for trace events.

### `_emit_optional_trace(trace_sink: Callable[[dict[str, Any]], None] | None, event: dict[str, Any]) -> None`

### `_user_name(actor: ActorDescriptor | None) -> str`

### `_memories_str(user_name: str, pipeline_input: MemoryPipelineInput) -> str`

### `_extract_memories_with_production_prompt(*, segments: list[TranscriptSegment], user_name: str, memories_str: str, language: str | None, source_type: str, high_recall: bool, typed: bool = False, trace_sink: Callable[[dict[str, Any]], None] | None = None, trace_context: dict[str, Any] | None = None, retry_attempts: int = 0, route_family: str = 'current') -> list[ProductionLikeMemory]`

### `_validated_predicate(memory: ProductionLikeMemory) -> str | None`

Validate and normalize the predicate from extracted memory.

Does fuzzy matching against TYPED_PREDICATES so that minor LLM output
variations (extra whitespace, slight rewording, predicate: value format)
still resolve to the correct typed predicate instead of falling through
to the generic 'related_to' fallback.

### `_infer_predicate_from_content(content: str) -> str | None`

Infer the best predicate from memory content text as a secondary fallback.

When the LLM fails to provide a valid predicate (or we're running in
non-typed mode where no predicate field exists), scan the memory content
for signal words that indicate which typed predicate should apply.
Returns None only when no inference is possible (truly generic content).

### `_resolve_predicate(memory: ProductionLikeMemory) -> str`

Resolve the final predicate for a memory fact with full fallback chain.

Priority order:
  1. Validated predicate from LLM output (fuzzy-matched)
  2. Content-based inference from memory text
  3. Category-based fallback ('learned' for interesting, 'is_currently_true' otherwise)

This replaces the old pattern of ``_validated_predicate(memory) or _predicate(memory.category)``
so that 'related_to' is never emitted — we always try to find a specific predicate first.

### `_model_uncertainty_reasons(memory: ProductionLikeMemory) -> list[str]`

### `_frame_arguments(arguments: dict[str, object], confidence: str) -> dict[str, FrameObject]`

### `_frame_argument_value(value: object) -> str | int | float | bool | dict[str, Any] | None`

### `_frame_modality(memory: ProductionLikeMemory) -> Modality`

Preserve typed extractor epistemics instead of flattening every fact to asserted.

### `_frame_polarity(memory: ProductionLikeMemory) -> Literal['negative', 'neutral']`

Expose explicit stopped/negated state changes for conflict routing and scoring.

### `_memory_llm(temperature: float | None = None)`

### `_language_instruction(language: str | None) -> str`

### `_calibration(memory: ProductionLikeMemory, events: list[RawContextEvent]) -> _CalibrationResult`

### `_has_ocr_uncertainty(events: list[RawContextEvent]) -> bool`

### `_has_unknown_speaker(events: list[RawContextEvent]) -> bool`

### `_has_actor_supported_quote(memory_content: str, events: list[RawContextEvent], *, min_overlap: int) -> bool`

True when an actor-authored event directly anchors the memory wording.

### `_has_self_report_source(memory_content: str, events: list[RawContextEvent], *, quote_anchor: str | None = None) -> bool`

True when a user-attributed memory is backed by user/self-report wording.

Speaker labels are often unavailable in fixture exports, so accept either an
actor-authored event or first-person language in the literal quote/event that
also overlaps the memory. This blocks passive media narration and team/AI
suggestions from becoming durable facts about the recording user.

### `_has_direct_self_report_evidence(memory_content: str, events: list[RawContextEvent], *, quote_anchor: str | None = None) -> bool`

True for terse but explicit first-person support for a user memory.

Three shared content words is too strict for valid short memories such as
"I use Raycast" or "we chose Linear", where the quote is first-person and
the extracted object is intentionally concise.  Keep provenance strict, but
allow a lower overlap bar for direct self-reports.

### `_has_first_person_language(text: str) -> bool`

### `_is_user_attributed(memory: ProductionLikeMemory) -> bool`

### `_has_non_actor_speaker(events: list[RawContextEvent]) -> bool`

### `_is_passive_media_monologue(events: list[RawContextEvent]) -> bool`

### `_has_third_party_signal(text: str, events: list[RawContextEvent]) -> bool`

### `_has_speculative_signal(text: str) -> bool`

### `_has_low_value_memory_text(text: str) -> bool`

Detect summary-shaped outputs that describe conversation activity, not durable memory.

These phrases commonly arise when the model converts weak evidence into
meta-commentary ("discussed X", "expressed interest in Y") instead of a
concrete preference/decision/fact.  They are routed away from auto-create.

### `_has_external_information_signal(text: str, events: list[RawContextEvent]) -> bool`

Detect product/news/documentation facts not explicitly tied to the user.

Prompt guardrails ban these, but a model can still convert passive media,
docs, or meeting chatter into durable memories.  Keep direct first-person
user reports reviewable/creatable; demote product/news-shaped statements
that lack self-report provenance.

### `_has_future_plan_signal(text: str) -> bool`

### `_has_health_signal(text: str) -> bool`

### `_find_supporting_quote_for_event(memory_content: str, event: RawContextEvent, *, quote_anchor: str | None = None) -> str | None`

Return a quote that is actually present in this evidence event.

The best quote in a chunk may come from a different event.  Attaching that
same quote to every EvidenceSpan makes unrelated events look grounded, so a
span only receives a quote when the quote anchor or source text belongs to
that exact event.

### `_supporting_events(memory_content: str, events: list[RawContextEvent], *, quote_anchor: str | None = None) -> list[RawContextEvent] | None`

Return only events whose text has meaningful overlap with the memory content.

### `_has_sufficient_evidence(memory_content: str, events: list[RawContextEvent], *, quote_anchor: str | None = None) -> bool`

Reject extracted memories without grounded source support.

The production prompt often paraphrases first-person speech into third-person
memories, so exact containment is too strict.  But allowing evidence fallback
when only stopwords overlap lets unsupported memories leak into the benchmark.
Require meaningful source-token overlap, and when the typed extractor emits a
quote_anchor, require that anchor to be a literal source substring.

### `_quote_anchor_is_supported(quote_anchor: str | None, events: list[RawContextEvent]) -> bool`

True when no anchor is supplied or the anchor is a real source quote.

### `_evidence_overlap_count(text_a: str, text_b: str) -> int`

Count meaningful words shared by two texts.

### `_meaningful_words(text: str) -> set[str]`

### `_events_by_conversation(events: list[RawContextEvent]) -> dict[str, list[RawContextEvent]]`

### `_chunks(events: list[RawContextEvent], size: int) -> Iterable[list[RawContextEvent]]`

### `_to_transcript_segment(event: RawContextEvent, index: int) -> TranscriptSegment`

### `_frame_subject(memory: ProductionLikeMemory, actor: ActorDescriptor | None, *, allow_non_user: bool = False)`

Resolve frame subject, optionally preserving route-specific non-user subjects.

### `_actor_subject(actor: ActorDescriptor | None)`

### `_category_value(category: Any) -> str`

### `_frame_type(category: Any) -> Literal['interest', 'personal_fact']`
