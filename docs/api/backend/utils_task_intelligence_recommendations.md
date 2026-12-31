# `utils.task_intelligence.recommendations`

<small>`utils/task_intelligence/recommendations.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/task_intelligence/recommendations.py)</small>

Facts → filters → one judgment → trace for What Matters Now.

**`MAX_SHORTLIST_SIZE`** = `20`

**`MAX_RECOMMENDATIONS`** = `3`

**`ATTENTION_TIER_RESERVED_CAPACITY`** = `{0: 10, 1: 8, 2: 2}`

**`PROJECTION_TTL`** = `timedelta(minutes=30)`

**`MAX_LOCAL_SNAPSHOT_TTL`** = `timedelta(hours=1)`

**`DEFAULT_LATER_TTL`** = `timedelta(days=1)`

**`DISMISS_TTL`** = `timedelta(days=30)`

**`PROMPT_VERSION`** = `'what-matters-now.v2'`

**`POLICY_VERSION`** = `'ranking.v2'`

**`FACT_DEFINITION_VERSION`** = `'facts.v2'`


## class `SnapshotValidationError(ValueError)`

## class `JudgmentSelection(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`subject_kind`** = `RecommendationSubjectKind`
- **`subject_id`** = `str`
- **`why_now`** = `str`
- **`recommended_action`** = `str`
- **`alternative_action`** = `Optional[str]`

## class `EvaluationSubject`

Decorators: `dataclass(frozen=True)`

- **`kind`** = `RecommendationSubjectKind`
- **`subject_id`** = `str`
- **`feedback_subject_kind`** = `FeedbackSubjectKind`
- **`feedback_subject_id`** = `str`
- **`destination_task_id`** = `Optional[str]`
- **`destination_workstream_id`** = `Optional[str]`
- **`headline`** = `str`
- **`label`** = `Optional[str]`
- **`evidence_preview`** = `str`
- **`evidence_refs`** = `tuple[EvidenceRef, ...]`
- **`facts`** = `DeterministicFacts`
- **`eligibility`** = `ShortlistEligibility`
- **`material_token`** = `str`
- **`explicit_user_intent`** = `bool`

## class `RecommendationJudgment(Protocol)`

- **`model_version`** = `str`

### `judge(self, subjects: list[EvaluationSubject]) -> list[JudgmentSelection]`

## Functions

### `candidate_recommendation_dedupe_key(candidate_id: str) -> str`

Return the cross-surface Candidate attention identity.

### `valid_evidence(raw: Any, *, device_id: Optional[str] = None) -> tuple[EvidenceRef, ...]`

Public evidence normalization for fixture and live-eval harnesses.

### `build_evaluation_subject(*, kind: RecommendationSubjectKind, subject_id: str, feedback_subject_kind: Optional[FeedbackSubjectKind] = None, feedback_subject_id: Optional[str] = None, destination_task_id: Optional[str] = None, destination_workstream_id: Optional[str] = None, headline: str, label: Optional[str], evidence: tuple[EvidenceRef, ...], facts: DeterministicFacts, is_open: bool, unexpired: bool, recent_material_activity: bool, material_token: str, quality_eligible: bool = True, evidence_preview: Optional[str] = None, explicit_user_intent: bool = False) -> EvaluationSubject`

Public EvaluationSubject builder for fixture and live-eval harnesses.

### `filter_shortlist(subjects: list[EvaluationSubject], suppressed_dedupe_keys: set[str]) -> list[EvaluationSubject]`

Apply typed attention gates, then build a stable kind/workstream-balanced recall set.

### `evaluate(uid: str, request: EvaluationRequest, *, judgment: RecommendationJudgment, account_generation: int = 0, now: Optional[datetime] = None, firestore_client: Any = None) -> WhatMattersNowProjection`

### `get_debug_projection(uid: str, evaluation_id: str, *, device_id: Optional[str], account_generation: int = 0, now: Optional[datetime] = None, firestore_client: Any = None) -> Optional[DecisionDebugProjection]`

### `register_intervention(uid: str, request: InterventionCreate, *, idempotency_key: str, account_generation: int = 0, now: Optional[datetime] = None, firestore_client: Any = None) -> InterventionRecord`

### `record_feedback(uid: str, request: FeedbackCreate, *, idempotency_key: str, account_generation: int = 0, now: Optional[datetime] = None, firestore_client: Any = None) -> FeedbackRecord`

### `record_outcome(uid: str, request: OutcomeCreate, *, idempotency_key: str, account_generation: int = 0, now: Optional[datetime] = None, firestore_client: Any = None) -> OutcomeRecord`

### `ingest_context_snapshot(uid: str, snapshot: NormalizedContextSnapshot, *, account_generation: int = 0, idempotency_key: str | None = None, now: Optional[datetime] = None, firestore_client: Any = None) -> SnapshotReceipt`

### `ingest_open_loop_snapshot(uid: str, snapshot: OpenLoopSnapshot, *, account_generation: int = 0, idempotency_key: str | None = None, now: Optional[datetime] = None, firestore_client: Any = None) -> SnapshotReceipt`

## Internal functions

### `_stable_id(prefix: str, *parts: object) -> str`

### `_recommendation_dedupe_key(subject: EvaluationSubject) -> str`

### `_as_aware(value: Any) -> Optional[datetime]`

### `_iso_token(value: Any) -> str`

### `_valid_evidence(raw: Any, *, device_id: Optional[str] = None) -> tuple[EvidenceRef, ...]`

### `_context_signals(kind: RecommendationSubjectKind, subject_id: str, snapshot: Optional[NormalizedContextSnapshot]) -> list[ContextMatchSignal]`

### `_days_to_due(due_at: Any, now: datetime) -> Optional[float]`

### `_stored_confidence(value: Any) -> float`

Coerce a stored confidence to a float, treating anything malformed as 0.0.

Mirrors ``database.candidates._stored_confidence``, which already reads these very
fields off ``action_items`` documents. ``dict.get(key, default)`` returns ``None``
when the key is present with a null value, so the default never fires and a bare
``float(...)`` raises TypeError; booleans must not be promoted to 1.0/0.0 either.

### `_recent(updated_at: Any, now: datetime) -> bool`

### `_eligibility(*, is_open: bool, unexpired: bool, facts: DeterministicFacts, recent_material_activity: bool, has_evidence: bool = True, quality_eligible: bool = True) -> ShortlistEligibility`

### `_canonical_evidence_preview(facts: DeterministicFacts, evidence: tuple[EvidenceRef, ...]) -> str`

### `_subject(*, kind: RecommendationSubjectKind, subject_id: str, feedback_subject_kind: Optional[FeedbackSubjectKind] = None, feedback_subject_id: Optional[str] = None, destination_task_id: Optional[str] = None, destination_workstream_id: Optional[str] = None, headline: str, label: Optional[str], evidence: tuple[EvidenceRef, ...], facts: DeterministicFacts, is_open: bool, unexpired: bool, recent_material_activity: bool, material_token: str, quality_eligible: bool = True, evidence_preview: Optional[str] = None, explicit_user_intent: bool = False) -> EvaluationSubject`

### `_build_subjects(state: dict[str, list[dict[str, Any]]], *, context: Optional[NormalizedContextSnapshot], open_loop_snapshots: list[OpenLoopSnapshot], now: datetime) -> list[EvaluationSubject]`

### `_attention_tier(subject: EvaluationSubject) -> Optional[int]`

Return a deterministic trigger tier, never a relevance score.

Recency only establishes freshness. It cannot, by itself, earn attention.
The holistic judgment remains the sole relevance ordering step.

### `_round_robin(groups: dict[str, list[EvaluationSubject]]) -> list[EvaluationSubject]`

### `_balanced_tier(subjects: list[EvaluationSubject]) -> list[EvaluationSubject]`

### `_material_version(subjects: list[EvaluationSubject], *, suppressed_dedupe_keys: set[str], context: Optional[NormalizedContextSnapshot], open_loops: list[OpenLoopSnapshot], model_version: str) -> str`

### `_validate_snapshot_window(generated_at: datetime, expires_at: datetime, now: datetime) -> None`
