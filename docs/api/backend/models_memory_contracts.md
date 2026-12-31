# `models.memory_contracts`

<small>`models/memory_contracts.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/memory_contracts.py)</small>

**`DURABLE_MEMORY_PATCH_FACT_SOURCE`** = `'durable_memory_patch'`

**`_STABLE_ALLOWED_USE_BY_STATE`** = `{LifecycleState.working: 'read_with_status', LifecycleState.active: 'stable_profile_fact', LifecycleState.context_only: `

**`_SECRET_RISK_FLAGS`** = `{'secret', 'credential', 'pii_secret', 'security_sensitive'}`


## class `MemoryExtractionError(RuntimeError)`

A strict memory extraction failed before producing a valid batch.

This is the extraction boundary's own contract, not the provider stack's:
callers decide what an absent batch means for their write, and they must be
able to catch it without importing an LLM client.

### `__init__(self, extractor: str, message: Optional[str] = None)`

## class `WorkingObservationExtractionError(MemoryExtractionError)`

A strict L1 extraction failed before producing a valid batch.

### `__init__(self, stage: str)`

## class `LifecycleState(str, Enum)`

- **`working`** = `'working'`
- **`active`** = `'active'`
- **`context_only`** = `'context_only'`
- **`review`** = `'review'`
- **`superseded`** = `'superseded'`
- **`rejected`** = `'rejected'`
- **`hidden`** = `'hidden'`

## class `DurablePatchDecision(str, Enum)`

- **`add`** = `'add'`
- **`update`** = `'update'`
- **`merge`** = `'merge'`
- **`add_evidence`** = `'add_evidence'`
- **`keep_both`** = `'keep_both'`
- **`skip_duplicate`** = `'skip_duplicate'`
- **`context_only`** = `'context_only'`
- **`reject`** = `'reject'`
- **`review`** = `'review'`

## class `EvidenceRef(BaseModel)`

- **`evidence_id`** = `str`
- **`source_id`** = `Optional[str]`
- **`source_type`** = `Optional[str]`
- **`quote`** = `Optional[str]`
- **`artifact_ref`** = `Dict[str, Any]`

## class `L1MemoryArchiveClass(str, Enum)`

- **`general`** = `'general'`
- **`sensitive`** = `'sensitive'`

## class `L1MemoryArchiveItem(BaseModel)`

- **`schema_version`** = `str`
- **`archive_id`** = `str`
- **`user_id`** = `str`
- **`source_id`** = `str`
- **`source_type`** = `str`
- **`text`** = `str`
- **`archive_class`** = `L1MemoryArchiveClass`
- **`source_refs`** = `List[Dict[str, Any]]`
- **`evidence_quotes`** = `List[str]`
- **`speaker_label`** = `Optional[str]`
- **`speaker_scope`** = `str`
- **`about`** = `str`
- **`subject_scope`** = `SkipJsonSchema[Optional[str]]`
- **`valid_to`** = `SkipJsonSchema[Optional[AwareDatetime]]`
- **`confidence`** = `str`
- **`risk_flags`** = `List[str]`
- **`allowed_use`** = `Optional[str]`
- **`normal_search_allowed`** = `bool`
- **`is_stable_profile_fact`** = `bool`
- **`search_result_label`** = `str`
- **`extractor_version`** = `str`

### `validate_archive_confidence(cls, value: str) -> str`

`@field_validator('confidence')` `@classmethod`

### `validate_text(cls, value: str) -> str`

`@field_validator('text')` `@classmethod`

### `derive_archive_policy_and_id(self)`

`@model_validator(mode='after')`

## class `WorkingMemoryObservation(BaseModel)`

- **`schema_version`** = `str`
- **`observation_id`** = `str`
- **`packet_id`** = `Optional[str]`
- **`content`** = `str`
- **`evidence_ids`** = `List[str]`
- **`source_refs`** = `List[Dict[str, Any]]`
- **`subject_entity_id`** = `Optional[str]`
- **`subject_scope`** = `str`
- **`literal_observation`** = `Optional[str]`
- **`speaker_attribution`** = `str`
- **`source_mode`** = `str`
- **`relationship_to_user`** = `str`
- **`subject`** = `str`
- **`interpretation_level`** = `str`
- **`why_captured`** = `Optional[str]`
- **`status`** = `LifecycleState`
- **`confidence`** = `str`
- **`risk_flags`** = `List[str]`
- **`route_hint`** = `Optional[str]`
- **`allowed_use`** = `Optional[str]`
- **`predicate`** = `Optional[str]`
- **`arguments`** = `Dict[str, Any]`
- **`qualifiers`** = `Dict[str, Any]`
- **`extractor_version`** = `str`

### `validate_confidence(cls, value: str) -> str`

`@field_validator('confidence')` `@classmethod`

### `normalize_speaker_attribution(cls, value: str) -> str`

`@field_validator('speaker_attribution')` `@classmethod`

### `normalize_source_mode(cls, value: str) -> str`

`@field_validator('source_mode')` `@classmethod`

### `normalize_relationship_to_user(cls, value: str) -> str`

`@field_validator('relationship_to_user')` `@classmethod`

### `normalize_subject(cls, value: str) -> str`

`@field_validator('subject')` `@classmethod`

Allow arbitrary subject descriptions — not restricted to a fixed enum.

Common aliases are normalized for consistency, but any descriptive value
is accepted (e.g. "Milo (cat)", "Sarah", "neighborhood coffee shop").

### `normalize_interpretation_level(cls, value: str) -> str`

`@field_validator('interpretation_level')` `@classmethod`

### `derive_read_policy(self)`

`@model_validator(mode='after')`

## class `SourceBackedMemoryCandidate(BaseModel)`

- **`schema_version`** = `str`
- **`candidate_id`** = `str`
- **`user_id`** = `str`
- **`source_id`** = `str`
- **`source_type`** = `str`
- **`source_version`** = `str`
- **`text`** = `str`
- **`evidence_ids`** = `List[str]`
- **`source_refs`** = `List[Dict[str, Any]]`
- **`captured_at`** = `AwareDatetime`
- **`expires_at`** = `AwareDatetime`
- **`initial_tier`** = `MemoryTier`
- **`archive_id`** = `Optional[str]`
- **`default_access_candidate`** = `bool`
- **`risk_flags`** = `List[str]`
- **`extractor_version`** = `str`

### `validate_required_text(cls, value: str) -> str`

`@field_validator('candidate_id', 'user_id', 'source_id', 'source_type', 'source_version', 'text')` `@classmethod`

### `validate_candidate_tier(self)`

`@model_validator(mode='after')`

## class `L2SearchRequest(BaseModel)`

- **`query`** = `str`
- **`reason`** = `str`
- **`search_type`** = `str`
- **`max_results`** = `int`

### `validate_max_results(cls, value: int) -> int`

`@field_validator('max_results')` `@classmethod`

## class `L2SearchPlan(BaseModel)`

- **`schema_version`** = `str`
- **`packet_id`** = `str`
- **`search_budget`** = `int`
- **`searches`** = `List[L2SearchRequest]`
- **`same_user_only`** = `bool`
- **`read_only`** = `bool`

### `validate_budget(cls, value: int) -> int`

`@field_validator('search_budget')` `@classmethod`

### `enforce_search_budget_and_scope(self)`

`@model_validator(mode='after')`

## class `L2SearchResult(BaseModel)`

- **`result_id`** = `str`
- **`content_hash`** = `str`
- **`status`** = `LifecycleState`
- **`source`** = `str`
- **`score`** = `Optional[float]`
- **`content`** = `Optional[str]`
- **`metadata`** = `Dict[str, Any]`

## class `L2MemoryRoute(BaseModel)`

- **`schema_version`** = `str`
- **`route`** = `Literal['durable', 'review', 'discard', 'hidden']`
- **`memory_text`** = `Optional[str]`
- **`evidence_quotes`** = `List[str]`
- **`confidence`** = `str`
- **`reason`** = `str`
- **`drop_reason`** = `Optional[Literal['ephemeral_chatter', 'third_party_or_unknown_speaker', 'ui_or_ocr_context', 'unsupported_or_too_noisy', 'secret_or_security_sensitive', 'duplicate', 'not_future_useful', 'missing_user_tie']]`

### `validate_route_confidence(cls, value: str) -> str`

`@field_validator('confidence')` `@classmethod`

### `validate_route_contract(self)`

`@model_validator(mode='after')`

## class `DurableMemoryPatch(BaseModel)`

- **`schema_version`** = `str`
- **`patch_id`** = `str`
- **`packet_id`** = `str`
- **`run_id`** = `str`
- **`observed_head_commit_id`** = `Optional[str]`
- **`idempotency_key`** = `str`
- **`decision`** = `DurablePatchDecision`
- **`result_status`** = `LifecycleState`
- **`evidence_ids`** = `List[str]`
- **`evidence_refs`** = `List[EvidenceRef]`
- **`target_memory_id`** = `Optional[str]`
- **`new_memory_id`** = `Optional[str]`
- **`memory_text`** = `Optional[str]`
- **`predicate`** = `Optional[str]`
- **`arguments`** = `Dict[str, Any]`
- **`supersedes`** = `List[str]`
- **`rationale`** = `Optional[str]`
- **`confidence`** = `Literal['high', 'medium', 'low']`
- **`relationship_to_user`** = `Literal['self', 'owned_work', 'adopted', 'asking_about', 'encountered', 'other_speaker', 'unclear']`
- **`subject_entity_id`** = `Optional[str]`
- **`subject_label`** = `Optional[str]`
- **`aboutness`** = `Literal['primary_user', 'user_owned_project', 'user_relationship', 'third_party', 'unclear']`
- **`initial_tier`** = `MemoryTier`
- **`target_tier`** = `Optional[MemoryTier]`
- **`target_visibility`** = `Optional[str]`
- **`target_user_asserted`** = `Optional[bool]`
- **`clear_graph_assertion`** = `bool`
- **`mutation_metadata`** = `Optional[Dict[str, Any]]`
- **`visibility`** = `str`
- **`user_asserted`** = `bool`
- **`ledger_schema_version`** = `Optional[str]`
- **`kind`** = `MemoryKind`
- **`subject_scope`** = `MemorySubjectScope`
- **`slot`** = `Optional[str]`
- **`body`** = `Optional[str]`
- **`valid_from`** = `Optional[AwareDatetime]`
- **`valid_to`** = `Optional[AwareDatetime]`
- **`curation_weight`** = `int`
- **`trigger_condition`** = `Dict[str, Any]`
- **`intent_backed`** = `bool`
- **`write_reason`** = `Optional[LedgerWriteReason]`

### `validate_target_visibility(cls, value: Optional[str]) -> Optional[str]`

`@field_validator('target_visibility')` `@classmethod`

### `validate_decision_contract(self)`

`@model_validator(mode='after')`

## Functions

### `derive_allowed_use(status: LifecycleState | str, risk_flags: Optional[List[str]] = None) -> str`

### `deterministic_contract_id(namespace: str, payload: Dict[str, Any]) -> str`

### `filter_l1_archive_for_normal_search(items: List[L1MemoryArchiveItem], query: Optional[str] = None) -> List[L1MemoryArchiveItem]`

## Internal functions

### `_canonical_json(value: Any) -> str`
