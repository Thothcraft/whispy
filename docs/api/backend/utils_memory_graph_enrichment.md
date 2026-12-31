# `utils.memory.graph_enrichment`

<small>`utils/memory/graph_enrichment.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/graph_enrichment.py)</small>

Canonical-apply-only graph enrichment contracts.

Planning may happen outside this module (including an LLM), but this module
accepts only a typed plan and an authoritative ``MemoryItem`` snapshot.  It
never writes graph documents directly and never parses model output.

**`SNAKE_CASE_PREDICATE`** = `re.compile('^[a-z][a-z0-9]*(?:_[a-z0-9]+)*$')`

**`GRAPH_ENRICHMENT_PLAN_VERSION`** = `'canonical_memory_graph_enrichment_plan.v1'`

**`GRAPH_ENRICHMENT_RECEIPT_VERSION`** = `'canonical_memory_graph_enrichment_receipt.v1'`


## class `GraphEnrichmentError(ValueError)`

Typed validation failure; no apply should be attempted.

### `__init__(self, code: str, message: str)`

## class `GraphEnrichmentStatus(str, Enum)`

- **`ready`** = `'ready'`
- **`already_enriched`** = `'already_enriched'`
- **`blocked`** = `'blocked'`

## class `GraphEnrichmentPlan(BaseModel)`

Server-validated deterministic graph plan, not a raw LLM response.

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`schema_version`** = `Literal['canonical_memory_graph_enrichment_plan.v1']`
- **`subject_entity_id`** = `str`
- **`predicate`** = `str`
- **`arguments`** = `Dict[str, Any]`
- **`subject`** = `GraphRelationEndpoint | None`
- **`object`** = `GraphRelationEndpoint | None`
- **`qualifiers`** = `Dict[str, Any]`
- **`plan_hash`** = `str`

### `validate_subject(cls, value: str) -> str`

`@field_validator('subject_entity_id')` `@classmethod`

### `validate_predicate(cls, value: str) -> str`

`@field_validator('predicate')` `@classmethod`

### `normalize_and_hash(self) -> 'GraphEnrichmentPlan'`

`@model_validator(mode='after')`

### `promotion_plan(self) -> PromotionGraphPlan`

## class `GraphEnrichmentReceipt(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`schema_version`** = `Literal['canonical_memory_graph_enrichment_receipt.v1']`
- **`receipt_id`** = `str`
- **`uid`** = `str`
- **`memory_id`** = `str`
- **`item_revision`** = `int`
- **`content_hash`** = `str`
- **`evidence_ids`** = `List[str]`
- **`account_generation`** = `int`
- **`source_generation`** = `int`
- **`plan_hash`** = `str`

### `validate_identity(cls, value: str) -> str`

`@field_validator('uid', 'memory_id', 'content_hash', 'plan_hash')` `@classmethod`

### `validate_counters(cls, value: int) -> int`

`@field_validator('item_revision', 'account_generation', 'source_generation')` `@classmethod`

### `normalize_evidence(cls, value: List[str]) -> List[str]`

`@field_validator('evidence_ids')` `@classmethod`

### `derive_receipt_id(self) -> 'GraphEnrichmentReceipt'`

`@model_validator(mode='after')`

## class `GraphEnrichmentResult(BaseModel)`

- **`status`** = `GraphEnrichmentStatus`
- **`plan`** = `Optional[GraphEnrichmentPlan]`
- **`receipt`** = `Optional[GraphEnrichmentReceipt]`
- **`operation`** = `Optional[MemoryOperation]`
- **`patch_payload`** = `Dict[str, Any]`
- **`block_code`** = `Optional[str]`
- **`reason`** = `Optional[str]`

## Functions

### `prepare_graph_enrichment(*, item: MemoryItem, plan: GraphEnrichmentPlan | PromotionGraphPlan | Dict[str, Any], account_generation: int, source_generation: int, expected_item_revision: Optional[int] = None, expected_content_hash: Optional[str] = None, expected_evidence_ids: Optional[List[str]] = None, observed_head_commit_id: Optional[str] = None, existing_graph_assertion: Optional[MemoryGraphAssertion | Dict[str, Any]] = None, allow_replan: bool = False, planner_version: Optional[str] = None) -> GraphEnrichmentResult`

Validate a graph plan and build a canonical apply operation/payload.

This function is pure.  A caller must submit the returned operation and
payload to ``apply_long_term_patch_firestore``; writing an assertion or
mutating a ``MemoryItem`` directly is intentionally unsupported.

### `validate_graph_enrichment(**kwargs: Any) -> GraphEnrichmentResult`

## Internal functions

### `_blocked(code: str, reason: str) -> GraphEnrichmentResult`

### `_coerce_plan(plan: GraphEnrichmentPlan | PromotionGraphPlan | Dict[str, Any]) -> GraphEnrichmentPlan`

### `_current_evidence_ids(item: MemoryItem) -> List[str]`

### `_normalize_expected_evidence_ids(values: object) -> Optional[List[str]]`

Return a validated evidence fence while retaining a runtime trust boundary.

### `_assertion_matches_current_item(*, item: MemoryItem, assertion: Any, evidence_ids: List[str], plan: GraphEnrichmentPlan) -> bool`
