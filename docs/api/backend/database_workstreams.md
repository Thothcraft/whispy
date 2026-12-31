# `database.workstreams`

<small>`database/workstreams.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/workstreams.py)</small>

Canonical workstream persistence and atomic task/workflow transactions.

**`WORKSTREAMS_COLLECTION`** = `'workstreams'`

**`EVENTS_COLLECTION`** = `'events'`

**`ARTIFACTS_COLLECTION`** = `'artifact_refs'`

**`ARTIFACT_HEADS_COLLECTION`** = `'artifact_heads'`

**`CHECKPOINTS_COLLECTION`** = `'continuation_checkpoints'`

**`WORK_INTENT_RECEIPTS_COLLECTION`** = `'work_intent_receipts'`

**`MUTATION_RECEIPTS_COLLECTION`** = `'workflow_mutation_receipts'`

**`CANDIDATES_COLLECTION`** = `'candidates'`

**`ACTION_ITEMS_COLLECTION`** = `'action_items'`

**`CANDIDATE_INTEGRATION_OUTBOX_COLLECTION`** = `'candidate_integration_outbox'`

**`TASK_INTELLIGENCE_CONTROL_COLLECTION`** = `'task_intelligence_control'`

**`TASK_INTELLIGENCE_CONTROL_DOCUMENT`** = `'state'`


## class `FirestoreWorkstreams`

### `__init__(self, space_id: str, *, firestore_client: Any = None, transaction: Any = None)`

### `update_document(self, workstream_id: str, update: WorkstreamUpdate, *, idempotency_key: str, account_generation: int, firestore_client: Any = None) -> Workstream`

### `append_event_document(self, workstream_id: str, event: WorkstreamEventCreate, *, idempotency_key: str, account_generation: int, firestore_client: Any = None, required_status: Optional[WorkstreamStatus] = None) -> WorkstreamEvent`

### `create_artifact_document(self, workstream_id: str, proposal: ArtifactDescriptorCreate, *, idempotency_key: str, account_generation: int, firestore_client: Any = None) -> ArtifactDescriptor`

### `transition_artifact_document(self, workstream_id: str, artifact_id: str, request: ArtifactStatusTransitionRequest, *, idempotency_key: str, account_generation: int, firestore_client: Any = None) -> ArtifactDescriptor`

### `upsert_checkpoint_document(self, workstream_id: str, checkpoint: ContinuationCheckpointUpsert, *, idempotency_key: str, account_generation: int, firestore_client: Any = None) -> ContinuationCheckpoint`

### `resolve_candidate_document(self, candidate: CandidateRecord, account_generation: int, *, firestore_client: Any = None) -> CandidateResolutionReceipt`

### `resolve_intent_document(self, request: TaskOriginWorkIntent | GoalOriginWorkIntent, *, idempotency_key: str, account_generation: int, firestore_client: Any = None) -> WorkIntentReceipt`

### `import_links_documents(self, request: TaskGoalLinkImportRequest, *, idempotency_key: str, account_generation: int, firestore_client: Any = None) -> TaskGoalLinkImportReport`

### `get(self, workstream_id: str) -> WorkstreamEntity | None`

### `create(self, draft: WorkstreamCreate, *, mutation_id: str | None = None) -> WorkstreamEntity`

### `list_open(self, *, limit: int = 500, account_generation: int | None = None) -> list[WorkstreamEntity]`

### `list_for_goal(self, goal_id: str, *, include_archived: bool = False, limit: int = 100) -> list[WorkstreamEntity]`

### `update(self, workstream_id: str, patch: PortWorkstreamUpdate, *, idempotency_key: str, account_generation: int) -> WorkstreamEntity`

### `append_event(self, workstream_id: str, event: dict[str, Any], *, idempotency_key: str, account_generation: int) -> WorkstreamEventEntity`

### `list_events(self, workstream_id: str, *, after_sequence: int = 0, limit: int = 100) -> list[WorkstreamEventEntity]`

### `create_artifact_descriptor(self, workstream_id: str, proposal: dict[str, Any], *, idempotency_key: str, account_generation: int) -> ArtifactDescriptorEntity`

### `transition_artifact_status(self, workstream_id: str, artifact_id: str, request: dict[str, Any], *, idempotency_key: str, account_generation: int) -> ArtifactDescriptorEntity`

### `list_artifact_descriptors(self, workstream_id: str, *, limit: int = 100) -> list[ArtifactDescriptorEntity]`

### `upsert_continuation_checkpoint(self, workstream_id: str, checkpoint: dict[str, Any], *, idempotency_key: str, account_generation: int) -> ContinuationCheckpointEntity`

### `list_continuation_checkpoints(self, workstream_id: str) -> list[ContinuationCheckpointEntity]`

### `resolve_candidate(self, candidate: dict[str, Any], account_generation: int) -> dict[str, Any]`

### `resolve_work_intent(self, request: dict[str, Any], *, idempotency_key: str, account_generation: int) -> dict[str, Any]`

### `import_task_goal_links(self, request: dict[str, Any], *, idempotency_key: str, account_generation: int) -> dict[str, Any]`

### `get_goal_detail(self, goal_id: str) -> dict[str, Any]`

### `get_workstream_detail(self, workstream_id: str) -> dict[str, Any]`

### `purge(self, space_id: str) -> int`

**Internal methods**

### `_read(self, ref)`

### `_post_commit(self, callback)`

### `_transaction_write(self, transaction, operation, ref, *args, **kwargs)`

### `_apply_transaction(self, fn, transaction, *, task_writes = False)`

### `_touch(self)`

### `_fence(self)`

### `_task_write(self, transaction, operation, ref, payload)`

### `_import_links_atomic(self, request, idempotency_key, account_generation)`

UoW variant reads the entire bounded import before staging any row.

The module's resumable, per-link transaction policy remains unchanged.

## Functions

### `get_workstream(uid: str, workstream_id: str, *, account_generation: Optional[int] = None, firestore_client: Any = None) -> Optional[Workstream]`

### `get_workstream_goal_id(uid: str, workstream_id: str, *, firestore_client: Any = None) -> Optional[str]`

### `get_task_workflow_control(uid: str, *, firestore_client: Any = None) -> TaskWorkflowControl`

### `list_open_workstreams(uid: str, *, limit: int = 500, account_generation: Optional[int] = None, firestore_client: Any = None) -> list[Workstream]`

### `list_workstreams_for_goal(uid: str, goal_id: str, *, include_archived: bool = False, limit: int = 100, firestore_client: Any = None) -> list[Workstream]`

### `update_workstream(uid: str, workstream_id: str, update: WorkstreamUpdate, *, idempotency_key: str, account_generation: int, firestore_client: Any = None) -> Workstream`

### `append_workstream_event(uid: str, workstream_id: str, event: WorkstreamEventCreate, *, idempotency_key: str, account_generation: int, firestore_client: Any = None, required_status: Optional[WorkstreamStatus] = None) -> WorkstreamEvent`

### `list_workstream_events(uid: str, workstream_id: str, *, after_sequence: int = 0, limit: int = 100, firestore_client: Any = None) -> list[WorkstreamEvent]`

### `create_artifact_descriptor(uid: str, workstream_id: str, proposal: ArtifactDescriptorCreate, *, idempotency_key: str, account_generation: int, firestore_client: Any = None) -> ArtifactDescriptor`

### `transition_artifact_status(uid: str, workstream_id: str, artifact_id: str, request: ArtifactStatusTransitionRequest, *, idempotency_key: str, account_generation: int, firestore_client: Any = None) -> ArtifactDescriptor`

### `list_artifact_descriptors(uid: str, workstream_id: str, *, limit: int = 100, firestore_client: Any = None) -> list[ArtifactDescriptor]`

### `upsert_continuation_checkpoint(uid: str, workstream_id: str, checkpoint: ContinuationCheckpointUpsert, *, idempotency_key: str, account_generation: int, firestore_client: Any = None) -> ContinuationCheckpoint`

### `list_continuation_checkpoints(uid: str, workstream_id: str, *, firestore_client: Any = None) -> list[ContinuationCheckpoint]`

### `resolve_workstream_candidate(uid: str, candidate: CandidateRecord, account_generation: int, *, firestore_client: Any = None) -> CandidateResolutionReceipt`

`@invalidate_around_write`

### `resolve_work_intent(uid: str, request: TaskOriginWorkIntent | GoalOriginWorkIntent, *, idempotency_key: str, account_generation: int, firestore_client: Any = None) -> WorkIntentReceipt`

### `import_task_goal_links(uid: str, request: TaskGoalLinkImportRequest, *, idempotency_key: str, account_generation: int, firestore_client: Any = None) -> TaskGoalLinkImportReport`

### `get_goal_detail(uid: str, goal_id: str, *, firestore_client: Any = None) -> GoalDetailProjection`

### `get_workstream_detail(uid: str, workstream_id: str, *, firestore_client: Any = None) -> WorkstreamDetailProjection`

## Internal functions

### `_get_db(firestore_client: Any = None) -> Any`

### `_stable_id(prefix: str, *parts: object) -> str`

### `_snapshot_dict(snapshot: Any) -> dict[str, Any]`

### `_task_responses_from_snapshots(snapshots: Any, *, context: str) -> list[ActionItemResponse]`

### `_user_ref(uid: str, *, firestore_client: Any = None)`

### `_workstream_ref(uid: str, workstream_id: str, *, firestore_client: Any = None)`

### `_task_ref(uid: str, task_id: str, *, firestore_client: Any = None)`

### `_candidate_ref(uid: str, candidate_id: str, *, firestore_client: Any = None)`

### `_candidate_outbox_ref(uid: str, candidate_id: str, *, firestore_client: Any = None)`

### `_control_ref(uid: str, *, firestore_client: Any = None)`

### `_mutation_receipt_ref(uid: str, *, operation: str, idempotency_key: str, account_generation: int, firestore_client: Any)`

### `_mutation_hash(payload: Any) -> str`

### `_begin_mutation(write_transaction: Any, *, uid: str, operation: str, idempotency_key: str, account_generation: int, request_payload: Any, firestore_client: Any) -> tuple[Any, Optional[dict[str, Any]], str]`

### `_finish_mutation(write_transaction: Any, receipt_ref: Any, *, request_hash: str, result: dict[str, Any], now: datetime) -> None`

### `_validate_control(snapshot: Any, *, uid: str, account_generation: int) -> None`

### `_assert_workstream_generation(snapshot: Any, *, account_generation: int) -> None`

### `_workstream_payload(snapshot: Any) -> dict[str, Any]`

### `_workstream_from_snapshot(snapshot: Any) -> Workstream`

### `_task_storage(*, task_id: str, description: str, goal_id: Optional[str], workstream_id: str, source: str, now: datetime, owner: TaskOwner = TaskOwner.user, provenance: Optional[list[dict[str, Any]]] = None, due_at: Optional[datetime] = None, due_confidence: Optional[float] = None, priority: Optional[TaskPriority] = None, recurrence_rule: Optional[str] = None, recurrence_parent_id: Optional[str] = None, account_generation: int = 0) -> dict[str, Any]`

### `_workstream_storage(*, workstream_id: str, title: str, objective: str, goal_id: Optional[str], now: datetime, summary: str = '', latest_event_sequence: int = 1, account_generation: int = 0) -> dict[str, Any]`

### `_initial_event_storage(*, uid: str, workstream_id: str, source_key: str, summary: str, evidence_refs: list[Any], now: datetime) -> tuple[str, dict[str, Any]]`

### `_assert_goal_exists(uid: str, goal_id: Optional[str], *, account_generation: int, transaction: Any, firestore_client: Any) -> None`
