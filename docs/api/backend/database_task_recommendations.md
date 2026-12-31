# `database.task_recommendations`

<small>`database/task_recommendations.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/task_recommendations.py)</small>

Persistence for attributable task feedback and derived attention projections.

**`FEEDBACK_COLLECTION`** = `'task_feedback'`

**`OUTCOMES_COLLECTION`** = `'task_outcomes'`

**`INTERVENTIONS_COLLECTION`** = `'task_interventions'`

**`ATTENTION_OVERRIDES_COLLECTION`** = `'task_attention_overrides'`

**`PROJECTIONS_COLLECTION`** = `'task_recommendation_projections'`

**`DECISIONS_COLLECTION`** = `'task_recommendation_decisions'`

**`CONTEXT_SNAPSHOTS_COLLECTION`** = `'task_context_snapshots'`

**`OPEN_LOOP_SNAPSHOTS_COLLECTION`** = `'task_open_loop_snapshots'`

**`SNAPSHOT_RECEIPTS_COLLECTION`** = `'task_snapshot_receipts'`

**`MAX_DECISION_HISTORY_PER_DEVICE`** = `24`

**`TASK_INTELLIGENCE_CONTROL_COLLECTION`** = `'task_intelligence_control'`

**`TASK_INTELLIGENCE_CONTROL_DOCUMENT`** = `'state'`


## class `TaskRecommendationStoreError(RuntimeError)`

## class `IdempotencyConflictError(TaskRecommendationStoreError)`

## class `InterventionNotFoundError(TaskRecommendationStoreError)`

## class `AttributionChainNotFoundError(TaskRecommendationStoreError)`

## class `StaleSnapshotError(TaskRecommendationStoreError)`

## class `RecommendationGenerationMismatchError(TaskRecommendationStoreError)`

## Functions

### `get_intervention(uid: str, intervention_id: str, *, account_generation: int = 0, firestore_client: Any = None) -> Optional[dict[str, Any]]`

### `create_intervention(uid: str, request: InterventionCreate, *, idempotency_key: str, account_generation: int = 0, now: datetime, firestore_client: Any = None) -> tuple[InterventionRecord, bool]`

### `save_projection(uid: str, *, device_scope: str, projection: WhatMattersNowProjection, decisions: list[DecisionRecord], account_generation: int = 0, firestore_client: Any = None) -> WhatMattersNowProjection`

### `get_projection(uid: str, *, device_scope: str, now: datetime, include_expired: bool = False, account_generation: int = 0, firestore_client: Any = None) -> Optional[WhatMattersNowProjection]`

### `get_decisions(uid: str, evaluation_id: str, *, device_scope: str, account_generation: int = 0, firestore_client: Any = None) -> list[DecisionRecord]`

### `get_evaluation_projection(uid: str, evaluation_id: str, *, device_scope: str, now: datetime, account_generation: int = 0, firestore_client: Any = None) -> Optional[WhatMattersNowProjection]`

### `create_feedback(uid: str, request: FeedbackCreate, *, idempotency_key: str, now: datetime, override_expires_at: Optional[datetime], account_generation: int = 0, firestore_client: Any = None) -> tuple[FeedbackRecord, bool]`

### `list_active_override_dedupe_keys(uid: str, *, now: datetime, account_generation: int = 0, firestore_client: Any = None) -> set[str]`

### `link_feedback_completion_candidate(uid: str, feedback_id: str, candidate_id: str, *, account_generation: int, firestore_client: Any = None) -> None`

### `create_outcome(uid: str, request: OutcomeCreate, *, idempotency_key: str, now: datetime, account_generation: int = 0, firestore_client: Any = None) -> tuple[OutcomeRecord, bool]`

### `replace_context_snapshot(uid: str, snapshot: NormalizedContextSnapshot, *, account_generation: int = 0, idempotency_key: str | None = None, firestore_client: Any = None) -> SnapshotReceipt`

### `get_context_snapshot(uid: str, device_id: str, *, now: datetime, account_generation: int = 0, firestore_client: Any = None) -> Optional[NormalizedContextSnapshot]`

### `replace_open_loop_snapshot(uid: str, snapshot: OpenLoopSnapshot, *, account_generation: int = 0, idempotency_key: str | None = None, firestore_client: Any = None) -> SnapshotReceipt`

### `list_open_loop_snapshots(uid: str, *, device_id: str, now: datetime, account_generation: int, firestore_client: Any = None) -> list[OpenLoopSnapshot]`

### `load_canonical_product_state(uid: str, *, account_generation: int = 0, firestore_client: Any = None) -> dict[str, list[dict[str, Any]]]`

Load bounded canonical state; device-local execution state is loaded separately.

## Internal functions

### `_get_db(firestore_client: Any = None) -> Any`

### `_user_ref(uid: str, *, firestore_client: Any = None)`

### `_control_ref(uid: str, *, firestore_client: Any = None)`

### `_validate_generation(snapshot: Any, *, uid: str, account_generation: int) -> None`

### `_without_generation(payload: dict[str, Any]) -> dict[str, Any]`

### `_snapshot_dict(snapshot: Any) -> dict[str, Any]`

### `_record_malformed_embedded_payload(*, evaluation_id: str, error: ValidationError) -> None`

### `_stable_id(prefix: str, *parts: object) -> str`

### `_request_hash(payload: dict[str, Any]) -> str`

### `_cleanup_expired_snapshot_receipts(uid: str, *, now: datetime, firestore_client: Any) -> None`

### `_decision_records(raw_records: list[Any], evaluation_id: str) -> list[DecisionRecord]`

Build DecisionRecord objects from stored decision dicts, skipping a malformed one.

DecisionRecord is extra='forbid', so a legacy or schema-drifted audit record would raise
ValidationError and 500 the whole recommendation read. Skip such a record rather than fail the
batch; unexpected errors still propagate. Sorted by subject_id to match the caller.

### `_valid_evaluation_projection(raw_projection: Any, evaluation_id: str, now: datetime) -> Optional[WhatMattersNowProjection]`

Build a WhatMattersNowProjection from a stored projection dict, or None if unusable.

The stored projection was validated with no guard, so a legacy or schema-drifted doc would raise
ValidationError and 500 the recommendation read. Treat a malformed (or non-dict, stale, or
id-mismatched) projection as absent, consistent with this reader's other None returns.

### `_first_chain_record(user_ref: Any, collection_name: str, attribution_chain_id: str, account_generation: int) -> Optional[dict[str, Any]]`

### `_outcome_matches_chain(user_ref: Any, request: OutcomeCreate, source: dict[str, Any]) -> bool`
