# `models.memory_promotion`

<small>`models/memory_promotion.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/memory_promotion.py)</small>

Server-owned canonical promotion and graph-admission contracts.

Long-term memory is a state transition, never a create-time option.  The
promotion planner may propose a compact structured graph plan, but deterministic
code binds that plan to the current short-term item revision, content, and
evidence before the authoritative apply transaction accepts it.

**`PROMOTION_ADMISSION_VERSION`** = `'canonical_memory_promotion_admission.v1'`

**`PROMOTION_GRAPH_PLAN_VERSION`** = `'canonical_memory_graph_plan.v1'`

**`PROMOTION_GRAPH_PLAN_V2_VERSION`** = `'canonical_memory_graph_plan.v2'`

**`PROMOTION_GRAPH_ASSERTION_VERSION`** = `'canonical_memory_graph_assertion.v1'`

**`PROMOTION_GRAPH_ASSERTION_V2_VERSION`** = `'canonical_memory_graph_assertion.v2'`

**`PROMOTION_PLANNER_ID`** = `'canonical_batched_promotion'`

**`PROMOTION_PLANNER_VERSION`** = `'v2'`

**`PROMOTION_GRAPH_SUBJECT_MAX_LENGTH`** = `200`

**`PROMOTION_GRAPH_PREDICATE_MAX_LENGTH`** = `64`

**`PROMOTION_GRAPH_ARGUMENT_MAX_COUNT`** = `16`

**`PROMOTION_GRAPH_ARGUMENT_KEY_MAX_LENGTH`** = `64`

**`PROMOTION_GRAPH_ARGUMENTS_MAX_JSON_BYTES`** = `8 * 1024`

**`PROMOTION_GRAPH_ARGUMENTS_MAX_DEPTH`** = `8`


## class `GraphRelationEndpoint(BaseModel)`

A typed graph endpoint whose identity is derived from its source label.

- **`entity_id`** = `str`
- **`label`** = `str`
- **`node_type`** = `CanonicalGraphNodeType`

### `validate_nonblank(cls, value: str) -> str`

`@field_validator('label', 'node_type')` `@classmethod`

### `normalize_entity_id(self)`

`@model_validator(mode='after')`

## class `PromotionGraphPlan(BaseModel)`

A non-empty graph assertion generated in the same L2 planning call.

- **`schema_version`** = `Literal['canonical_memory_graph_plan.v1', 'canonical_memory_graph_plan.v2']`
- **`subject_entity_id`** = `str`
- **`predicate`** = `str`
- **`arguments`** = `Dict[str, Any]`
- **`subject`** = `GraphRelationEndpoint | None`
- **`object`** = `GraphRelationEndpoint | None`
- **`qualifiers`** = `Dict[str, Any]`
- **`plan_hash`** = `str`

### `validate_subject_entity_id(cls, value: str) -> str`

`@field_validator('subject_entity_id')` `@classmethod`

### `validate_predicate(cls, value: str) -> str`

`@field_validator('predicate')` `@classmethod`

### `validate_arguments(cls, value: Any) -> Dict[str, Any]`

`@field_validator('arguments', mode='before')` `@classmethod`

### `validate_qualifiers(cls, value: Any) -> Dict[str, Any]`

`@field_validator('qualifiers', mode='before')` `@classmethod`

### `hash_payload(self) -> Dict[str, Any]`

### `derive_or_validate_hash(self)`

`@model_validator(mode='after')`

## class `PromotionAdmissionReceipt(BaseModel)`

Server-authored proof that one exact ST revision passed L2 admission.

- **`receipt_version`** = `Literal['canonical_memory_promotion_admission.v1']`
- **`receipt_id`** = `str`
- **`planner_id`** = `Literal['canonical_batched_promotion']`
- **`planner_version`** = `Literal['v2']`
- **`decision`** = `Literal['durable']`
- **`memory_id`** = `str`
- **`source_item_revision`** = `int`
- **`output_content_hash`** = `str`
- **`evidence_ids`** = `List[str]`
- **`graph_plan_hash`** = `str`
- **`supersedes`** = `List[str]`

### `validate_nonblank(cls, value: str) -> str`

`@field_validator('memory_id', 'output_content_hash', 'graph_plan_hash')` `@classmethod`

### `validate_revision(cls, value: int) -> int`

`@field_validator('source_item_revision')` `@classmethod`

### `validate_evidence(cls, value: List[str]) -> List[str]`

`@field_validator('evidence_ids')` `@classmethod`

### `normalize_supersedes(cls, value: List[str]) -> List[str]`

`@field_validator('supersedes')` `@classmethod`

### `identity_payload(self) -> Dict[str, Any]`

### `derive_or_validate_id(self)`

`@model_validator(mode='after')`

## class `MemoryGraphAssertion(BaseModel)`

Atomic, authoritative per-memory KG assertion.

Shared entity/edge indexes are projections of this document.  Keeping the
assertion next to the memory commit means an active Long-term item can never
exist without a version-fenced graph representation.

- **`schema_version`** = `Literal['canonical_memory_graph_assertion.v1', 'canonical_memory_graph_assertion.v2']`
- **`assertion_id`** = `str`
- **`uid`** = `str`
- **`memory_id`** = `str`
- **`item_revision`** = `int`
- **`content_hash`** = `str`
- **`evidence_ids`** = `List[str]`
- **`subject_entity_id`** = `str`
- **`predicate`** = `str`
- **`arguments`** = `Dict[str, Any]`
- **`subject`** = `GraphRelationEndpoint | None`
- **`object`** = `GraphRelationEndpoint | None`
- **`qualifiers`** = `Dict[str, Any]`
- **`graph_plan_hash`** = `str`
- **`commit_id`** = `str`
- **`commit_sequence`** = `int`
- **`status`** = `Literal['active']`
- **`created_at`** = `AwareDatetime`

### `validate_nonblank(cls, value: str) -> str`

`@field_validator('assertion_id', 'uid', 'memory_id', 'content_hash', 'subject_entity_id', 'predicate', 'graph_plan_hash', 'commit_id')` `@classmethod`

### `validate_positive(cls, value: int) -> int`

`@field_validator('item_revision', 'commit_sequence')` `@classmethod`

### `validate_evidence(cls, value: List[str]) -> List[str]`

`@field_validator('evidence_ids')` `@classmethod`

### `validate_plan_hash(self)`

`@model_validator(mode='after')`

### `graph_records(self) -> Dict[str, List[Dict[str, Any]]]`

Derive stable graph nodes/edges without another model call.

## Functions

### `canonical_graph_entity_id(label: str) -> str`

Return the stable graph endpoint id for a readable entity label.

### `build_promotion_admission_receipt(*, memory_id: str, source_item_revision: int, output_content_hash: str, evidence_ids: List[str], graph_plan: PromotionGraphPlan, supersedes: List[str]) -> PromotionAdmissionReceipt`

### `build_memory_graph_assertion(*, uid: str, memory_id: str, item_revision: int, content_hash: str, evidence_ids: List[str], graph_plan: PromotionGraphPlan, commit_id: str, commit_sequence: int, created_at: datetime) -> MemoryGraphAssertion`

### `valid_promotion_admission(*, memory_id: str, source_item_revision: int, output_content_hash: str, evidence_ids: List[str], subject_entity_id: str | None, predicate: str | None, arguments: Dict[str, Any], supersedes: List[str], promotion: Dict[str, Any]) -> bool`

Validate the complete server-authored promotion proof for an ST item.

## Internal functions

### `_normalized_arguments(arguments: Dict[str, Any]) -> Dict[str, Any]`

### `_validate_json_value(value: Any, *, depth: int, ancestors: set[int]) -> None`

### `_validate_and_normalize_arguments(value: Any, *, require_nonempty: bool = True) -> Dict[str, Any]`
