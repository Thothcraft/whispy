# `models.candidate`

<small>`models/candidate.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/candidate.py)</small>

Universal Candidate lifecycle contracts for task and workstream proposals.

## class `CandidateSubjectKind(str, Enum)`

- **`task`** = `'task'`
- **`workstream`** = `'workstream'`

## class `CandidateAction(str, Enum)`

- **`create`** = `'create'`
- **`update`** = `'update'`
- **`complete`** = `'complete'`
- **`cancel`** = `'cancel'`
- **`supersede`** = `'supersede'`

## class `CandidateStatus(str, Enum)`

- **`pending`** = `'pending'`
- **`accepted`** = `'accepted'`
- **`rejected`** = `'rejected'`
- **`expired`** = `'expired'`

## class `SummaryTaskReference(BaseModel)`

The summary row the reader explicitly chose, not a client-authored task.

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`conversation_id`** = `StableId`
- **`action_item_index`** = `int`
- **`expected_description`** = `str`

## class `CandidateAcceptanceRequest(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`summary_item`** = `Optional[SummaryTaskReference]`

## class `WorkstreamProposal(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`title`** = `str`
- **`objective`** = `str`
- **`anchor_task`** = `TaskCreatePayload`

## class `CandidateCompatibilityMetadata(BaseModel)`

Released-client annotations retained outside the canonical task payload.

Staged-task clients historically supplied these fields for presentation and
ordering. They are carried on the Candidate envelope so the compatibility
projection remains lossless without weakening the strict task contract.

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`metadata`** = `Optional[str]`
- **`category`** = `Optional[str]`
- **`relevance_score`** = `Optional[int]`

## class `CandidateEnvelope(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`capture_confidence`** = `float`
- **`ownership_confidence`** = `float`
- **`goal_id`** = `Optional[StableId]`
- **`workstream_id`** = `Optional[StableId]`
- **`evidence_refs`** = `list[EvidenceRef]`
- **`source_surface`** = `str`
- **`compatibility`** = `Optional[CandidateCompatibilityMetadata]`
- **`reminder_origin`** = `Optional[ReminderOrigin]`

## class `TaskCreateCandidate(CandidateEnvelope)`

- **`subject_kind`** = `Literal[CandidateSubjectKind.task]`
- **`proposed_action`** = `Literal[CandidateAction.create]`
- **`task_change`** = `TaskCreatePayload`

## class `TaskMutationCandidate(CandidateEnvelope)`

- **`subject_kind`** = `Literal[CandidateSubjectKind.task]`
- **`task_id`** = `StableId`
- **`task_change`** = `TaskChangePayload`

### `validate_action_specific_change(self)`

`@model_validator(mode='after')`

## class `TaskUpdateCandidate(TaskMutationCandidate)`

- **`proposed_action`** = `Literal[CandidateAction.update]`

## class `TaskCompleteCandidate(TaskMutationCandidate)`

- **`proposed_action`** = `Literal[CandidateAction.complete]`

## class `TaskCancelCandidate(TaskMutationCandidate)`

- **`proposed_action`** = `Literal[CandidateAction.cancel]`

## class `TaskSupersedeCandidate(TaskMutationCandidate)`

- **`proposed_action`** = `Literal[CandidateAction.supersede]`

## class `WorkstreamCreateCandidate(CandidateEnvelope)`

- **`subject_kind`** = `Literal[CandidateSubjectKind.workstream]`
- **`proposed_action`** = `Literal[CandidateAction.create]`
- **`workstream_proposal`** = `WorkstreamProposal`

## class `CandidateCreate(RootModel[CandidateCreateUnion])`

Strict request union; each wire arm contains only fields valid for that action.

### `__get_pydantic_json_schema__(cls, core_schema: Any, handler: GetJsonSchemaHandler) -> JsonSchemaValue`

`@classmethod`

### `subject_kind(self) -> CandidateSubjectKind`

`@property`

### `proposed_action(self) -> CandidateAction`

`@property`

### `task_id(self) -> Optional[StableId]`

`@property`

### `task_change(self) -> Optional[TaskCreatePayload | TaskChangePayload]`

`@property`

### `workstream_proposal(self) -> Optional[WorkstreamProposal]`

`@property`

### `capture_confidence(self) -> float`

`@property`

### `ownership_confidence(self) -> float`

`@property`

### `goal_id(self) -> Optional[StableId]`

`@property`

### `workstream_id(self) -> Optional[StableId]`

`@property`

### `evidence_refs(self) -> list[EvidenceRef]`

`@property`

### `source_surface(self) -> str`

`@property`

### `reminder_origin(self) -> Optional[ReminderOrigin]`

`@property`

### `compatibility(self) -> Optional[CandidateCompatibilityMetadata]`

`@property`

## class `CandidateRecord(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`subject_kind`** = `CandidateSubjectKind`
- **`proposed_action`** = `CandidateAction`
- **`task_id`** = `Optional[StableId]`
- **`task_change`** = `Optional[TaskCreatePayload | TaskChangePayload]`
- **`workstream_proposal`** = `Optional[WorkstreamProposal]`
- **`capture_confidence`** = `float`
- **`ownership_confidence`** = `float`
- **`goal_id`** = `Optional[StableId]`
- **`workstream_id`** = `Optional[StableId]`
- **`evidence_refs`** = `list[EvidenceRef]`
- **`source_surface`** = `str`
- **`compatibility`** = `Optional[CandidateCompatibilityMetadata]`
- **`reminder_origin`** = `Optional[ReminderOrigin]`
- **`creation_receipt`** = `Optional[dict[str, Any]]`
- **`candidate_id`** = `StableId`
- **`status`** = `CandidateStatus`
- **`account_generation`** = `int`
- **`idempotency_key`** = `StableId`
- **`resolution_reason`** = `Optional[str]`
- **`result_task_id`** = `Optional[StableId]`
- **`result_workstream_id`** = `Optional[StableId]`
- **`created_at`** = `datetime`
- **`resolved_at`** = `Optional[datetime]`
- **`expires_at`** = `Optional[datetime]`

### `__get_pydantic_json_schema__(cls, core_schema: Any, handler: GetJsonSchemaHandler) -> JsonSchemaValue`

`@classmethod`

### `validate_proposal_shape(cls, value: Any)`

`@model_validator(mode='before')` `@classmethod`

### `validate_resolution(self)`

`@model_validator(mode='after')`

### `as_proposal(self) -> CandidateCreate`

### `from_storage(cls, value: dict[str, Any]) -> 'CandidateRecord'`

`@classmethod`

## class `CandidateListResponse(BaseModel)`

- **`candidates`** = `list[CandidateRecord]`
- **`has_more`** = `bool`

## class `CandidateResolutionRequest(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`reason`** = `Optional[str]`

## class `CandidateResolutionReceipt(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`
- **`creation_receipt`** = `Optional[dict[str, Any]]`
- **`candidate_id`** = `StableId`
- **`status`** = `CandidateStatus`
- **`receipt_id`** = `StableId`
- **`task_id`** = `Optional[StableId]`
- **`workstream_id`** = `Optional[StableId]`
- **`newly_resolved`** = `bool`
- **`resolved_at`** = `datetime`

## class `CandidateMigrationReport(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`
- **`workflow_mode`** = `TaskWorkflowMode`
- **`account_generation`** = `int`
- **`dry_run`** = `bool`
- **`scanned`** = `int`
- **`created`** = `int`
- **`reconciled`** = `int`
- **`unchanged`** = `int`
- **`failed`** = `int`
- **`failure_ids`** = `list[StableId]`
- **`checkpoint`** = `Optional[StableId]`

## class `CandidateMigrationRequest(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`after_id`** = `Optional[StableId]`
- **`limit`** = `int`
