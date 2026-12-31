# `routers.workstreams`

<small>`routers/workstreams.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/workstreams.py)</small>

Thread-behind-a-task APIs; workstream creation is intentionally intent-only.

## Functions

### `resolve_work_intent(request: WorkIntentRequest, idempotency_key: IdempotencyHeader, account_generation: AccountGenerationHeader, uid: str = Depends(require_canonical_task_user)) -> WorkIntentReceipt`

`@router.post('/v1/work-intents', tags=['tasks'], response_model=WorkIntentReceipt)`

Idempotent backend operation behind the “Work on this with Omi” affordance.

### `get_workstream_detail(workstream_id: str, uid: str = Depends(require_canonical_task_user)) -> WorkstreamDetailProjection`

`@router.get('/v1/workstreams/{workstream_id}', tags=['tasks'], response_model=WorkstreamDetailProjection)`

### `update_workstream(workstream_id: str, request: WorkstreamUpdate, idempotency_key: IdempotencyHeader, account_generation: AccountGenerationHeader, uid: str = Depends(require_canonical_task_user)) -> Workstream`

`@router.patch('/v1/workstreams/{workstream_id}', tags=['tasks'], response_model=Workstream)`

### `append_workstream_event(workstream_id: str, request: WorkstreamEventCreate, idempotency_key: IdempotencyHeader, account_generation: AccountGenerationHeader, uid: str = Depends(require_canonical_task_user)) -> WorkstreamEvent`

`@router.post('/v1/workstreams/{workstream_id}/events', tags=['tasks'], response_model=WorkstreamEvent)`

### `list_workstream_events(workstream_id: str, after_sequence: int = Query(0, ge=0), limit: int = Query(100, ge=1, le=500), uid: str = Depends(require_canonical_task_user)) -> list[WorkstreamEvent]`

`@router.get('/v1/workstreams/{workstream_id}/events', tags=['tasks'], response_model=list[WorkstreamEvent])`

### `create_artifact_descriptor(workstream_id: str, request: ArtifactDescriptorCreate, idempotency_key: IdempotencyHeader, account_generation: AccountGenerationHeader, uid: str = Depends(require_canonical_task_user)) -> ArtifactDescriptor`

`@router.post('/v1/workstreams/{workstream_id}/artifacts', tags=['tasks'], response_model=ArtifactDescriptor)`

### `transition_artifact_status(workstream_id: str, artifact_id: str, request: ArtifactStatusTransitionRequest, idempotency_key: IdempotencyHeader, account_generation: AccountGenerationHeader, uid: str = Depends(require_canonical_task_user)) -> ArtifactDescriptor`

`@router.patch('/v1/workstreams/{workstream_id}/artifacts/{artifact_id}/status', tags=['tasks'], response_model=ArtifactDescriptor)`

### `list_artifact_descriptors(workstream_id: str, limit: int = Query(100, ge=1, le=500), uid: str = Depends(require_canonical_task_user)) -> list[ArtifactDescriptor]`

`@router.get('/v1/workstreams/{workstream_id}/artifacts', tags=['tasks'], response_model=list[ArtifactDescriptor])`

### `upsert_continuation_checkpoint(workstream_id: str, runtime_id: str, request: ContinuationCheckpointUpsert, idempotency_key: IdempotencyHeader, account_generation: AccountGenerationHeader, uid: str = Depends(require_canonical_task_user)) -> ContinuationCheckpoint`

`@router.put('/v1/workstreams/{workstream_id}/checkpoints/{runtime_id}', tags=['tasks'], response_model=ContinuationCheckpoint)`

### `list_continuation_checkpoints(workstream_id: str, uid: str = Depends(require_canonical_task_user)) -> list[ContinuationCheckpoint]`

`@router.get('/v1/workstreams/{workstream_id}/checkpoints', tags=['tasks'], response_model=list[ContinuationCheckpoint])`

### `import_task_goal_links(request: TaskGoalLinkImportRequest, idempotency_key: IdempotencyHeader, account_generation: AccountGenerationHeader, uid: str = Depends(require_canonical_task_user)) -> TaskGoalLinkImportReport`

`@router.post('/v1/workflow-migrations/task-goal-links', tags=['tasks'], response_model=TaskGoalLinkImportReport)`

## Internal functions

### `_clean_id(id_val: str | None, field_name: str = 'id') -> str`

### `_raise_store_error(exc: Exception) -> NoReturn`
