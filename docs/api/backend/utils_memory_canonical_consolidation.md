# `utils.memory.canonical_consolidation`

<small>`utils/memory/canonical_consolidation.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/canonical_consolidation.py)</small>

Canonical intake dispositions and atomic, receipted Long-term admission.

**`CONSOLIDATION_BY`** = `'canonical_batched_consolidation'`


## class `ConsolidationAgentDecision(BaseModel)`

One total, item-addressed L2 route for a pending Short-term memory.

- **`source_memory_id`** = `str`
- **`route`** = `Literal['promote', 'archive', 'review', 'reject']`
- **`reconciliation`** = `Literal['create', 'replace', 'merge', 'duplicate', 'keep_both']`
- **`target_memory_id`** = `Optional[str]`
- **`supersedes`** = `List[str]`
- **`memory_text`** = `Optional[str]`
- **`evidence_ids`** = `List[str]`
- **`subject_entity_id`** = `Optional[str]`
- **`predicate`** = `Optional[str]`
- **`arguments`** = `Dict[str, Any]`
- **`relationship_to_user`** = `Literal['self', 'owned_work', 'adopted', 'asking_about', 'encountered', 'other_speaker', 'unclear']`
- **`aboutness`** = `Literal['primary_user', 'user_owned_project', 'user_relationship', 'third_party', 'unclear']`
- **`basis_for_memory`** = `Literal['explicit', 'recurring', 'inferred_pattern', 'weak_or_none']`
- **`confidence`** = `Literal['high', 'medium', 'low']`
- **`rationale`** = `str`

### `validate_route(self)`

`@model_validator(mode='after')`

## class `ConsolidationApplySkipped(Exception)`

A route could not be safely validated or committed.

### `__init__(self, reason: str)`

## class `RequiredIntakeCompletion`

Decorators: `dataclass`

- **`uid`** = `str`
- **`promoted_memory_ids`** = `list[str]`
- **`failed_memory_ids`** = `list[str]`

## class `ObservationIntakeBatch(BaseModel)`

- **`decisions`** = `List[ConsolidationAgentDecision]`

## class `ObservationIntakeCompletion(RequiredIntakeCompletion)`

Decorators: `dataclass`

- **`decided_memory_ids`** = `list[str]`
- **`error_code`** = `Optional[str]`

## Functions

### `apply_consolidation_decision(uid: str, *, decision: ConsolidationAgentDecision, pending_by_id: Dict[str, MemoryItem], control: MemoryControlState, run_id: str, now: datetime, db_client: Any, quarantine: bool = False) -> List[str]`

Atomically settle one source item, including LT graph assertion/supersedes.

### `complete_required_memory_item(uid, item, *, db_client, now, run_id)`

The existing required L2 route, addressed without scanning observations.

### `complete_receipted_required_intake(uid, *, db_client, now, run_id, limit = 5)`

Dream owns completion after inline success and crash recovery between phases.

### `complete_required_intake(uid, *, db_client, now, run_id, limit = 25, job_budget_guard = None)`

Complete receipted durable-required intake, with no cleanup model.

A rotating bounded cursor skips ordinary observations without starving
explicit submissions behind them. Existing facts are never candidates.
Every disposition retains the existing revision, source, generation and
graph-admission transaction fences and durable projection outbox.

### `plan_observation_intake(items: List[MemoryItem], *, llm = None) -> List[ConsolidationAgentDecision]`

Bound each provider request; split large partitions without dropping items.

### `observation_intake_enabled() -> bool`

Independent rollback; capture, required intake and reads remain available.

### `complete_observation_intake(uid, *, memory_ids, db_client, now, run_id, planner = None)`

Route committed observations independently of Dream cleanup eligibility.

The extraction caller is already a synchronous postprocessing leaf. Expiry
never discharges owed decisions. Failures retain the capture and its existing
maintenance-registry enrollment; bounded maintenance replays pending IDs.

### `complete_pending_observation_intake_sync(uid, *, db_client, now, run_id)`

### `async complete_pending_observation_intake(uid, *, db_client, now, run_id, job_budget_guard = None, planner = None)`

Maintenance recovery separates DB, provider and settlement executor steps.

## Internal functions

### `_read_control_state(uid: str, *, db_client: Any) -> MemoryControlState`

### `_consolidation_decision_identity(*, uid: str, source: MemoryItem, decision: ConsolidationAgentDecision, quarantine: bool = False) -> Payload`

Stable consolidation identity for idempotency across maintenance passes.

### `_ordered_route_evidence_ids(source: MemoryItem, decision: ConsolidationAgentDecision) -> List[str]`

### `_route_result_status(decision: ConsolidationAgentDecision) -> LifecycleState`

### `_route_target_tier(decision: ConsolidationAgentDecision, *, quarantine: bool) -> MemoryLayer`

### `_route_logical_payload(*, source: MemoryItem, decision: ConsolidationAgentDecision, quarantine: bool) -> Payload`

### `_new_consolidation_operation(*, uid: str, source: MemoryItem, decision: ConsolidationAgentDecision, control: MemoryControlState, evidence_ids: List[str], logical_payload: Payload, quarantine: bool) -> MemoryOperation`

### `_promotion_audit(*, source: MemoryItem, decision: ConsolidationAgentDecision, evidence_ids: List[str], now: datetime, quarantine: bool) -> Payload`

### `_processed_from_consolidation_decision(source: MemoryItem, decision: ConsolidationAgentDecision) -> ProcessedRequiredMemory`

### `_bind_required_promote_memory_text(source: MemoryItem, decision: ConsolidationAgentDecision) -> ConsolidationAgentDecision`

Keep promote text identical to L2 content so INV-MEM-4 receipt hashes match.

L2 commit and the promote patch are separate ledger applies. After a successful
L2 write the item is already processed with ``required=True``; a later pass or
mixed batch must still bind ``memory_text`` to that stored content, not a
rewritten planner string.

### `_required_intake_page(uid, *, db_client, cursor = None)`

Bounded processed-intake query with stable capture/id pagination.

### `_validate_observation_decision(item: MemoryItem, decision: ConsolidationAgentDecision) -> None`

Intake has no authority over other rows or attribution from captured speech.

### `_load_observation_intake(uid, memory_ids, *, db_client)`

### `_settle_observation_intake(uid, context, decisions, report, *, db_client, now, run_id)`

### `_observation_intake_failed(report, ids, exc)`

### `_pending_observation_ids(uid, *, db_client)`

Rotate over the existing registered query, including rows past TTL.
