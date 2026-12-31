# `database.candidates`

<small>`database/candidates.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/candidates.py)</small>

Canonical Candidate persistence and atomic task resolution.

**`CANDIDATES_COLLECTION`** = `'candidates'`

**`ACTION_ITEMS_COLLECTION`** = `'action_items'`

**`CANDIDATE_INTEGRATION_OUTBOX_COLLECTION`** = `'candidate_integration_outbox'`

**`CANDIDATE_IDEMPOTENCY_ALIASES_COLLECTION`** = `'candidate_idempotency_aliases'`

**`CANDIDATE_PENDING_CLAIMS_COLLECTION`** = `'candidate_pending_claims'`

**`CANDIDATE_RESOLUTION_CLAIMS_COLLECTION`** = `'candidate_resolution_claims'`

**`TASK_INTELLIGENCE_CONTROL_COLLECTION`** = `'task_intelligence_control'`

**`TASK_INTELLIGENCE_CONTROL_DOCUMENT`** = `'state'`

**`PENDING_CANDIDATE_SEMANTIC_VERSION`** = `'task-create.v1'`

**`WORKSTREAM_CANDIDATE_SEMANTIC_VERSION`** = `'workstream-create.v1'`

**`MAX_CANDIDATE_EVIDENCE_REFS`** = `20`

**`SUGGESTION_TTL`** = `timedelta(days=2)`

**`TASK_PRIORITY_RANK`** = `{TaskPriority.low: 0, TaskPriority.medium: 1, TaskPriority.high: 2}`


## class `CandidateStoreError(RuntimeError)`

## class `CandidateNotFoundError(CandidateStoreError)`

## class `CandidateConflictError(CandidateStoreError)`

## class `CandidateGenerationMismatchError(CandidateStoreError)`

## class `WorkstreamCandidateResolverUnavailableError(CandidateStoreError)`

## class `LegacyPromotionReservation`

Decorators: `dataclass(frozen=True)`

- **`task_id`** = `str`
- **`kind`** = `str`

## Functions

### `candidate_id_for_idempotency(uid: str, account_generation: int, idempotency_key: str) -> str`

### `task_id_for_candidate(uid: str, account_generation: int, candidate_id: str) -> str`

### `task_id_for_conversation_item(uid: str, account_generation: int, conversation_id: str, semantic_key: str, occurrence: int) -> str`

### `pending_candidate_semantic_identity(proposal: CandidateCreate) -> Optional[str]`

Return an exact, privacy-safe identity for task-create Candidates only.

Evidence, source, confidence, due-confidence, and priority are deliberately
annotations rather than task identity. The conservative identity keeps owner,
exact due instant, recurrence, and canonical links so distinct work cannot be
over-merged.

### `suggested_candidate_semantic_identity(proposal: CandidateCreate) -> Optional[str]`

Return the exact user-facing create identity for Suggested deduplication.

### `candidate_has_lapsed(candidate: CandidateRecord, *, now: datetime) -> bool`

Whether a pending Candidate's suggestion window has closed.

Storage reclamation is asynchronous, so a lapsed Candidate can still be
readable. Every read path must ask this rather than trusting `status`.

### `stored_candidate_has_lapsed(candidate: dict[str, Any], *, now: datetime) -> bool`

`candidate_has_lapsed` for a stored document that was never parsed into a record.

The recommendation reader loads canonical state as raw documents, so it cannot
ask the record-shaped question. It must still ask the same one: a deadline that
only one reader enforces is a deadline the other readers repeal.

### `create_candidate(uid: str, proposal: CandidateCreate, *, idempotency_key: str, account_generation: int, now: Optional[datetime] = None) -> CandidateRecord`

`@after_write('candidates')` `@invalidate_after_write`

Create one Candidate per request, coalescing exact pending or still-active accepted task creates.

### `get_candidate(uid: str, candidate_id: str) -> Optional[CandidateRecord]`

### `update_candidate_compatibility_score(uid: str, candidate_id: str, *, relevance_score: int, account_generation: int) -> CandidateRecord`

`@invalidate_after_write`

Update the released staged-task score on the canonical Candidate envelope.

### `list_candidates(uid: str, *, status: Optional[CandidateStatus] = None, account_generation: Optional[int] = None, limit: int = 100, offset: int = 0) -> list[CandidateRecord]`

### `list_candidates_compatibility_page(uid: str, *, account_generation: int, limit: int = 500, cursor: Any | None = None) -> tuple[list[CandidateRecord], int, Any | None]`

Return valid records, raw page size, and a snapshot cursor.

``parse_snapshots`` deliberately skips malformed rows. Compatibility
callers need the unparsed count as their pagination authority so one bad
document cannot make a non-final page look exhausted and hide later data.
The cursor is the last raw snapshot for the same reason. Using it with
``start_after`` keeps exhaustive compatibility scans linear in billed
document reads; Firestore offsets re-read every skipped prefix.

### `resolve_task_candidate(uid: str, candidate_id: str, *, account_generation: int, expected_task_links: Optional[tuple[Optional[str], Optional[str]]] = None, now: Optional[datetime] = None, summary_item: Optional[SummaryTaskReference] = None, review_edits: Optional[dict] = None) -> CandidateResolutionReceipt`

`@invalidate_after_write`

Atomically accept a task Candidate and create/update exactly one task.

### `resolve_candidate_without_mutation(uid: str, candidate_id: str, *, status: CandidateStatus, reason: Optional[str], account_generation: int, now: Optional[datetime] = None) -> CandidateResolutionReceipt`

`@invalidate_after_write`

### `reconcile_migrated_candidate(uid: str, candidate_id: str, *, status: CandidateStatus, account_generation: int, result_task_id: Optional[str] = None, reason: Optional[str] = None, resolved_at: Optional[datetime] = None, claim_token: Optional[str] = None) -> CandidateRecord`

`@invalidate_after_write`

Import legacy terminal history without replaying task mutations or side effects.

### `claim_candidate_for_legacy_promotion(uid: str, candidate_id: str, *, account_generation: int, now: Optional[datetime] = None, lease_seconds: int = 60, resume_active_claim: bool = False) -> str`

Fence a pending Candidate before its legacy staged projection mutates task state.

### `begin_candidate_legacy_promotion(uid: str, candidate_id: str, *, account_generation: int, claim_token: str, result_task_id: str, preferred_existing_task_id: Optional[str] = None, legacy_mutation_already_committed: bool = False, now: Optional[datetime] = None, lease_seconds: int = 60) -> LegacyPromotionReservation`

Persist the non-expiring resolution fence immediately before a legacy task write.

## Internal functions

### `_max_optional_confidence(*values: Optional[float]) -> Optional[float]`

### `_strongest_task_priority(*values: Optional[TaskPriority]) -> Optional[TaskPriority]`

### `_stable_contract_id(prefix: str, *parts: object) -> str`

### `_candidate_ref(uid: str, candidate_id: str)`

### `_task_ref(uid: str, task_id: str)`

### `_integration_outbox_ref(uid: str, candidate_id: str)`

### `_candidate_idempotency_alias_ref(uid: str, key_hash: str)`

### `_candidate_pending_claim_ref(uid: str, semantic_claim_id: str)`

### `_candidate_resolution_claim_ref(uid: str, candidate_id: str)`

### `_task_control_ref(uid: str)`

### `_validate_write_control(snapshot: Any, *, uid: str, account_generation: int) -> None`

### `_snapshot_dict(snapshot: Any) -> dict[str, Any]`

### `_claim_owner_is_active(claim: dict[str, Any], *, now: datetime) -> bool`

### `_claim_blocks_resolution(claim: dict[str, Any], *, now: datetime) -> bool`

### `_canonical_request_value(value: Any) -> Any`

### `_proposal_request_hash(uid: str, account_generation: int, proposal: CandidateCreate) -> str`

### `_semantic_due_value(value: Any) -> str`

### `_task_create_semantic_payload(task_change: TaskCreatePayload, *, goal_id: Optional[str], workstream_id: Optional[str]) -> dict[str, str]`

### `_pending_semantic_claim_id(uid: str, account_generation: int, proposal: CandidateCreate) -> Optional[str]`

### `_merge_candidate_annotations(existing: CandidateRecord, proposal: CandidateCreate) -> CandidateRecord`

### `_merge_task_provenance(current_task: dict[str, Any], evidence_refs: list[EvidenceRef]) -> list[dict[str, Any]]`

### `_accepted_task_is_active(task: Optional[dict[str, Any]], *, account_generation: int) -> bool`

### `_accepted_task_matches_semantic_claim(task: dict[str, Any], candidate: CandidateRecord) -> bool`

### `_stored_confidence(value: Any) -> float`

### `_stored_optional_confidence(value: Any) -> Optional[float]`

### `_stored_task_priority(value: Any) -> Optional[TaskPriority]`

### `_as_utc(value: Any) -> Optional[datetime]`

### `_suggestion_window_has_closed(*, status: str, created_at: Optional[datetime], expires_at: Optional[datetime], now: datetime) -> bool`

### `_task_create_storage(candidate: CandidateRecord, *, task_id: str, now: datetime) -> dict[str, Any]`

### `_task_update_storage(candidate: CandidateRecord, *, current_task: dict[str, Any], now: datetime) -> dict[str, Any]`
