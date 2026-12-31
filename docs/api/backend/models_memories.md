# `models.memories`

<small>`models/memories.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/memories.py)</small>

**`CATEGORY_BOOSTS`** = `{MemoryCategory.interesting.value: 1, MemoryCategory.system.value: 0, MemoryCategory.manual.value: 1, MemoryCategory.wor`


## class `MemoryCategory(str, Enum)`

- **`interesting`** = `'interesting'`
- **`system`** = `'system'`
- **`manual`** = `'manual'`
- **`workflow`** = `'workflow'`
- **`core`** = `'core'`
- **`hobbies`** = `'hobbies'`
- **`lifestyle`** = `'lifestyle'`
- **`interests`** = `'interests'`
- **`habits`** = `'habits'`
- **`work`** = `'work'`
- **`skills`** = `'skills'`
- **`learnings`** = `'learnings'`
- **`other`** = `'other'`
- **`auto`** = `'auto'`

## class `SubjectAttribution(str, Enum)`

- **`user`** = `'user'`
- **`third_party`** = `'third_party'`
- **`unknown`** = `'unknown'`
- **`legacy_assumed`** = `'legacy_assumed'`

## class `UncertaintyReason(str, Enum)`

- **`single_source`** = `'single_source'`
- **`low_capture_signal`** = `'low_capture_signal'`
- **`contradicted_by`** = `'contradicted_by'`
- **`stale`** = `'stale'`
- **`third_party_subject`** = `'third_party_subject'`

## class `MemoryCaptureContext(BaseModel)`

Original capture metadata, separate from API transport and device.

- **`source_type`** = `str`
- **`captured_at`** = `Optional[AwareDatetime]`
- **`source_id`** = `Optional[str]`
- **`source_version`** = `Optional[str]`
- **`source_signal`** = `Optional[str]`
- **`independence_group`** = `Optional[str]`
- **`lineage_id`** = `Optional[str]`
- **`attribution`** = `Optional[Literal['unknown', 'assistant', 'inferred', 'third_party', 'screen', 'user_spoken', 'user_written']]`
- **`quote_refs`** = `List[Dict[str, Any]]`

## class `Memory(BaseModel)`

- **`content`** = `str`
- **`category`** = `MemoryCategory`
- **`visibility`** = `Optional[str]`
- **`tags`** = `List[str]`
- **`headline`** = `Optional[str]`
- **`predicate`** = `Optional[str]`
- **`arguments`** = `Dict[str, Any]`
- **`subject_entity_id`** = `Optional[str]`
- **`subject_attribution`** = `SubjectAttribution`
- **`object_entity_ids`** = `List[str]`
- **`qualifiers`** = `Dict[str, Any]`
- **`capture_confidence`** = `Optional[float]`
- **`veracity`** = `Optional[float]`
- **`uncertainty_reasons`** = `List[str]`
- **`durability`** = `Optional[str]`
- **`subject_scope`** = `Optional[MemorySubjectScope]`
- **`valid_to`** = `Optional[datetime]`
- **`capture_context`** = `Optional[MemoryCaptureContext]`

### `map_legacy_categories(cls, v: Any) -> Any`

`@field_validator('category', mode='before')` `@classmethod`

Map legacy categories to new ones when creating memories

### `get_memories_as_str(memories: Sequence[Any]) -> str`

`@staticmethod`

### `render(self) -> str`

## class `Evidence(BaseModel)`

- **`evidence_id`** = `str`
- **`source_id`** = `Optional[str]`
- **`source_type`** = `str`
- **`artifact_ref`** = `Dict[str, Any]`
- **`source_signal`** = `str`
- **`extractor_id`** = `str`
- **`extractor_version`** = `str`
- **`capture_confidence`** = `float`
- **`independence_group`** = `str`
- **`redaction_status`** = `str`
- **`created_at`** = `datetime`
- **`client_device_id`** = `Optional[str]`
- **`source_version`** = `Optional[str]`
- **`lineage_id`** = `Optional[str]`
- **`attribution`** = `Optional[str]`
- **`quote_refs`** = `List[Dict[str, Any]]`
- **`captured_at`** = `Optional[AwareDatetime]`

### `from_source(*, source_id: Optional[str], source_type: str, source_signal: str, extractor_id: str, extractor_version: str, artifact_ref: Optional[Dict[str, Any]] = None, capture_confidence: Optional[float] = None, independence_group: Optional[str] = None, created_at: Optional[datetime] = None, client_device_id: Optional[str] = None) -> 'Evidence'`

`@staticmethod`

## class `MemoryDB(Memory)`

- **`id`** = `str`
- **`uid`** = `str`
- **`created_at`** = `datetime`
- **`updated_at`** = `datetime`
- **`memory_id`** = `Optional[str]`
- **`conversation_id`** = `Optional[str]`
- **`reviewed`** = `bool`
- **`user_review`** = `Optional[bool]`
- **`visibility`** = `Optional[str]`
- **`manually_added`** = `bool`
- **`edited`** = `bool`
- **`scoring`** = `Optional[str]`
- **`app_id`** = `Optional[str]`
- **`data_protection_level`** = `Optional[str]`
- **`is_locked`** = `bool`
- **`is_read`** = `bool`
- **`is_dismissed`** = `bool`
- **`kg_extracted`** = `bool`
- **`is_baseline`** = `bool`
- **`evidence`** = `List[Evidence]`
- **`memory_tier`** = `Optional[MemoryTier]`
- **`valid_at`** = `Optional[datetime]`
- **`invalid_at`** = `Optional[datetime]`
- **`superseded_by`** = `Optional[str]`
- **`canonical_memory_id`** = `Optional[str]`
- **`ledger_status`** = `Optional[MemoryItemStatus]`
- **`primary_capture_device`** = `Optional[str]`
- **`capture_device_ids`** = `List[str]`
- **`ledger_schema_version`** = `Optional[str]`
- **`kind`** = `Optional[MemoryKind]`
- **`subject_scope`** = `Optional[MemorySubjectScope]`
- **`slot`** = `Optional[str]`
- **`body`** = `Optional[str]`
- **`curation_weight`** = `int`
- **`trigger_condition`** = `Dict[str, Any]`
- **`intent_backed`** = `bool`
- **`write_reason`** = `Optional[LedgerWriteReason]`

### `layer(self) -> Optional[str]`

`@computed_field` `@property`

Canonical product lifecycle layer (Q6/WS-K); derived from memory_tier at serialization only.

### `__init__(self, **data: Any) -> None`

### `is_active(self) -> bool`

`@property`

A memory is active (currently true) until it is invalidated.

### `calculate_score(memory: 'MemoryDB') -> str`

`@staticmethod`

### `from_memory(memory: Memory, uid: str, conversation_id: Optional[str], manually_added: bool, *, source_id: Optional[str] = None, source_type: Optional[str] = None, source_signal: Optional[str] = None, source_captured_at: Optional[datetime] = None, artifact_ref: Optional[Dict[str, Any]] = None, extractor_id: str = 'memory_extractor', extractor_version: str = 'v1', capture_confidence: Optional[float] = None, independence_group: Optional[str] = None, subject_entity_id: Optional[str] = None, subject_attribution: Optional[SubjectAttribution] = None, client_device_id: Optional[str] = None) -> 'MemoryDB'`

`@staticmethod`

## class `ShortTermMemory(Memory)`

- **`id`** = `str`
- **`uid`** = `str`
- **`created_at`** = `datetime`
- **`updated_at`** = `datetime`
- **`evidence`** = `List[Evidence]`
- **`status`** = `str`
- **`allowed_uses`** = `List[str]`
- **`scope`** = `str`
- **`source_signal`** = `str`
- **`consolidated_at`** = `Optional[datetime]`
- **`consolidated_commit_id`** = `Optional[str]`
- **`soft_pruned_at`** = `Optional[datetime]`

### `from_memory(memory: Memory, uid: str, *, source_id: Optional[str], source_type: str, source_signal: str, artifact_ref: Optional[Dict[str, Any]] = None, extractor_id: str = 'short_term_extractor', extractor_version: str = 'v1', subject_entity_id: Optional[str] = None, subject_attribution: Optional[SubjectAttribution] = None, scope: str = 'global', importance: Optional[float] = None) -> 'ShortTermMemory'`

`@staticmethod`

## Functions

### `decide_initial_memory_tier(manually_added: bool, durability: Optional[str]) -> MemoryTier`

Tier a memory at birth.

Faithful to the memory design (memories are born short-term and promoted on
corroboration): user-asserted facts and explicitly long-horizon facts are
durable from the start; everything else starts short-term and can be
promoted later (see the corroboration path in process_conversation).

### `propositionize(content: str, category: Optional[MemoryCategory | str] = None) -> Dict[str, Any]`

### `render_memory(memory: Any) -> str`

### `structurally_conflicts(left: Any, right: Any) -> bool`

### `capture_confidence_for_source_signal(source_signal: str) -> float`

### `confidence_band(value: float) -> str`

### `compute_veracity(evidence_set: Optional[Sequence[EvidenceInput]], subject_attribution: SubjectAttribution | str = SubjectAttribution.unknown) -> float`

### `uncertainty_reasons_for(evidence_set: Optional[Sequence[EvidenceInput]], subject_attribution: SubjectAttribution | str = SubjectAttribution.unknown) -> List[str]`

### `confidence_fields_for_evidence(evidence_set: Optional[Sequence[EvidenceInput]], subject_attribution: SubjectAttribution | str = SubjectAttribution.unknown, existing_capture_confidence: Optional[float] = None) -> Dict[str, Any]`

### `merge_evidence_sets(existing: Sequence[EvidenceInput], incoming: Sequence[EvidenceInput]) -> List[Dict[str, Any]]`

## Internal functions

### `_clean_argument(value: str) -> str`

### `_default_subject(category: Optional[MemoryCategory | str]) -> Optional[str]`

### `_coerce_proposition(memory: Any) -> Dict[str, Any]`

### `_model_or_dict_to_dict(item: EvidenceInput) -> Dict[str, Any]`
