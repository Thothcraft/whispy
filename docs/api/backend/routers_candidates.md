# `routers.candidates`

<small>`routers/candidates.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/candidates.py)</small>

Canonical Candidate lifecycle API.

**`SUGGESTED_CANDIDATE_LIMIT`** = `5`

**`SUGGESTED_CANDIDATE_RAW_LIMIT`** = `500`

**`SUGGESTED_CANDIDATE_TTL`** = `candidates_db.SUGGESTION_TTL`


## Functions

### `create_candidate(request: CandidateCreate, idempotency_key: IdempotencyHeader, account_generation: AccountGenerationHeader, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/candidates', response_model=CandidateRecord, tags=['candidates'])`

### `list_candidates(candidate_status: Optional[CandidateStatus] = Query(default=None, alias='status'), limit: int = Query(default=100, ge=1, le=500), offset: int = Query(default=0, ge=0), surface: Optional[Literal['suggested']] = Query(default=None), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/candidates', response_model=CandidateListResponse, tags=['candidates'])`

### `migrate_staged_candidates(request: CandidateMigrationRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/candidates/migrate-staged', response_model=CandidateMigrationReport, tags=['candidates'])`

### `get_candidate_workflow_control(uid: str = Depends(auth.get_current_user_uid)) -> TaskWorkflowControl`

`@router.get('/v1/candidates/control', response_model=TaskWorkflowControl, tags=['candidates'])`

### `drain_candidate_integrations(account_generation: AccountGenerationHeader, limit: int = Query(default=100, ge=1, le=500), uid: str = Depends(auth.get_current_user_uid)) -> dict[str, int]`

`@router.post('/v1/candidates/integrations/drain', tags=['candidates'])`

### `prepare_conversation_task_candidate(request: SummaryTaskReference, account_generation: AccountGenerationHeader, idempotency_key: IdempotencyHeader, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/candidates/from-conversation', response_model=CandidateRecord, tags=['candidates'])`

Prepare only; the reader must separately accept to materialize a task.

### `get_candidate(candidate_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/candidates/{candidate_id}', response_model=CandidateRecord, tags=['candidates'])`

### `accept_candidate(candidate_id: str, account_generation: AccountGenerationHeader, uid: str = Depends(auth.get_current_user_uid), request: Optional[CandidateAcceptanceRequest] = None)`

`@router.post('/v1/candidates/{candidate_id}/accept', response_model=CandidateResolutionReceipt, tags=['candidates'])`

### `reject_candidate(candidate_id: str, request: CandidateResolutionRequest, account_generation: AccountGenerationHeader, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/candidates/{candidate_id}/reject', response_model=CandidateResolutionReceipt, tags=['candidates'])`

### `expire_candidate(candidate_id: str, request: CandidateResolutionRequest, account_generation: AccountGenerationHeader, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/candidates/{candidate_id}/expire', response_model=CandidateResolutionReceipt, tags=['candidates'])`

## Internal functions

### `_require_candidate_write_control(uid: str, account_generation: int) -> None`

### `_raise_store_error(exc: candidates_db.CandidateStoreError) -> None`

### `_require_suggested_rollout(uid: str)`

### `_has_suggested_candidate_shape(candidate: CandidateRecord, *, now: datetime, enforce_freshness: bool = True) -> bool`

### `_is_suggested_candidate(candidate: CandidateRecord, *, now: datetime) -> bool`

### `_suggested_candidates(candidates: list[CandidateRecord], *, limit: int, suppressed_dedupe_keys: set[str], now: Optional[datetime] = None) -> list[CandidateRecord]`
