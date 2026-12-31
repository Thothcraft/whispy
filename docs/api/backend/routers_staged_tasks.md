# `routers.staged_tasks`

<small>`routers/staged_tasks.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/staged_tasks.py)</small>

Released staged-task compatibility routes over universal Candidates.

``users/{uid}/staged_tasks`` is historical storage. Reads project its active
rows beside pending Candidates without mutating either store. New creates and
all task decisions use Candidate authority; an explicit mutation of a
historical row materializes only that row and retires it after the canonical
decision succeeds.

**`_LEGACY_EVIDENCE_PREFIX`** = `'legacy-staged-'`

**`_MISSING_TIMESTAMP`** = `datetime(1970, 1, 1, tzinfo=timezone.utc)`

**`_CANDIDATE_PAGE_SIZE`** = `500`


## class `CreateStagedTaskRequest(BaseModel)`

- **`description`** = `str`
- **`due_at`** = `datetime | None`
- **`source`** = `str | None`
- **`priority`** = `str | None`
- **`metadata`** = `str | None`
- **`category`** = `str | None`
- **`relevance_score`** = `int | None`

## class `BatchScoreEntry(BaseModel)`

- **`id`** = `str`
- **`relevance_score`** = `int`

## class `BatchUpdateScoresRequest(BaseModel)`

- **`scores`** = `List[BatchScoreEntry]`

## Functions

### `create_staged_task(request: CreateStagedTaskRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/staged-tasks', tags=['staged-tasks'], response_model=StagedTask)`

### `get_staged_tasks(limit: int = Query(100, ge=1, le=1000), offset: int = Query(0, ge=0), uid: str = Depends(auth.get_current_user_uid))`

`@router.get('/v1/staged-tasks', tags=['staged-tasks'], response_model=StagedTaskListResponse)`

### `clear_staged_tasks(uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/staged-tasks', tags=['staged-tasks'])`

### `delete_staged_task(task_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.delete('/v1/staged-tasks/{task_id}', tags=['staged-tasks'], response_model=StatusResponse)`

### `batch_update_staged_scores(request: BatchUpdateScoresRequest, uid: str = Depends(auth.get_current_user_uid))`

`@router.patch('/v1/staged-tasks/batch-scores', tags=['staged-tasks'], response_model=StatusResponse)`

### `promote_staged_task(uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/staged-tasks/promote', tags=['staged-tasks'], response_model=PromoteStagedTaskResponse)`

### `promote_staged_task_by_id(task_id: str, uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/staged-tasks/{task_id}/promote', tags=['staged-tasks'])`

### `migrate_ai_tasks(uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/staged-tasks/migrate', tags=['staged-tasks'], response_model=StatusResponse)`

### `migrate_conversation_items(limit: int = Query(default=50, ge=1, le=100, deprecated=True), cursor: str | None = Query(default=None, min_length=1, max_length=256, deprecated=True), uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/staged-tasks/migrate-conversation-items', tags=['staged-tasks'], response_model=MigrateConversationItemsResponse)`

### `restore_legacy_conversation_items(limit: int = Query(default=50, ge=1, le=100), cursor: str | None = Query(default=None, min_length=1, max_length=256), uid: str = Depends(auth.get_current_user_uid))`

`@router.post('/v1/action-items/restore-legacy-conversation-items', tags=['action-items'], response_model=RestoreLegacyConversationItemsResponse)`

## Internal functions

### `_control(uid: str)`

Read the account-generation fence; workflow mode is no longer entitlement.

### `_candidate_as_staged(candidate: CandidateRecord) -> dict`

### `_legacy_as_staged(row: dict) -> dict`

### `_candidate_legacy_row_ids(candidate: CandidateRecord) -> set[str]`

### `_is_staged_compatibility_candidate(candidate: CandidateRecord) -> bool`

### `_all_staged_compatibility_candidates(uid: str, *, account_generation: int) -> list[CandidateRecord]`

### `_active_historical_rows(uid: str) -> list[dict]`

### `_staged_row(uid: str, staged_id: str) -> dict | None`

### `_projected_timestamp(item: dict) -> float`

### `_staged_sort_key(item: dict) -> tuple`

### `_merged_staged_projection(uid: str, *, account_generation: int) -> list[dict]`

Pure read projection with canonical precedence and deterministic order.

### `_create_candidate_from_staged_row(uid: str, row: dict, *, account_generation: int) -> CandidateRecord`

### `_materialize_historical_candidate(uid: str, row: dict, *, account_generation: int) -> CandidateRecord`

### `_candidate_for_public_id(uid: str, task_id: str, *, account_generation: int) -> CandidateRecord | None`

### `_reject_pending_candidate(uid: str, candidate: CandidateRecord, *, account_generation: int, reason: str) -> None`

### `_retire_historical_row(uid: str, row_id: str) -> None`

### `_retire_candidate_historical_rows(uid: str, candidate: CandidateRecord) -> None`

### `_accept_candidate(uid: str, candidate: CandidateRecord, *, account_generation: int) -> dict`
