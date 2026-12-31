# `models.workstream`

<small>`models/workstream.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/workstream.py)</small>

Canonical backend-owned workstream, journal, artifact, and checkpoint contracts.

## class `WorkstreamStatus(str, Enum)`

- **`open`** = `'open'`
- **`paused`** = `'paused'`
- **`completed`** = `'completed'`
- **`archived`** = `'archived'`

## class `WorkstreamEventKind(str, Enum)`

- **`user_note`** = `'user_note'`
- **`conversation`** = `'conversation'`
- **`message`** = `'message'`
- **`screen_observation`** = `'screen_observation'`
- **`task_change`** = `'task_change'`
- **`decision`** = `'decision'`
- **`agent_update`** = `'agent_update'`
- **`artifact_version`** = `'artifact_version'`
- **`external_update`** = `'external_update'`
- **`system`** = `'system'`

## class `WorkstreamSensitivity(str, Enum)`

- **`normal`** = `'normal'`
- **`sensitive`** = `'sensitive'`
- **`restricted`** = `'restricted'`

## class `WorkstreamCreate(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`title`** = `str`
- **`objective`** = `str`
- **`goal_id`** = `Optional[StableId]`
- **`current_state_summary`** = `str`
- **`next_review_at`** = `Optional[datetime]`

## class `WorkstreamUpdate(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`title`** = `Optional[str]`
- **`objective`** = `Optional[str]`
- **`status`** = `Optional[WorkstreamStatus]`
- **`current_state_summary`** = `Optional[str]`
- **`next_review_at`** = `Optional[datetime]`

### `require_explicit_valid_patch(self)`

`@model_validator(mode='after')`

## class `Workstream(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`workstream_id`** = `StableId`
- **`goal_id`** = `Optional[StableId]`
- **`title`** = `str`
- **`objective`** = `str`
- **`status`** = `WorkstreamStatus`
- **`current_state_summary`** = `str`
- **`next_review_at`** = `Optional[datetime]`
- **`last_meaningful_progress_at`** = `Optional[datetime]`
- **`latest_event_sequence`** = `int`
- **`created_at`** = `datetime`
- **`updated_at`** = `datetime`

## class `WorkstreamEventCreate(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`kind`** = `WorkstreamEventKind`
- **`summary`** = `str`
- **`evidence_refs`** = `list[EvidenceRef]`
- **`sensitivity`** = `WorkstreamSensitivity`

## class `WorkstreamEvent(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`event_id`** = `StableId`
- **`workstream_id`** = `StableId`
- **`sequence`** = `int`
- **`kind`** = `WorkstreamEventKind`
- **`summary`** = `str`
- **`evidence_refs`** = `list[EvidenceRef]`
- **`sensitivity`** = `WorkstreamSensitivity`
- **`created_at`** = `datetime`

## class `ArtifactStatus(str, Enum)`

- **`draft`** = `'draft'`
- **`awaiting_review`** = `'awaiting_review'`
- **`approved`** = `'approved'`
- **`delivered`** = `'delivered'`
- **`superseded`** = `'superseded'`

## class `ArtifactDescriptorCreate(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`logical_key`** = `str`
- **`version`** = `int`
- **`supersedes_artifact_id`** = `Optional[StableId]`
- **`kind`** = `str`
- **`uri`** = `str`
- **`content_hash`** = `str`
- **`source_run_id`** = `Optional[StableId]`
- **`evidence_event_ids`** = `list[StableId]`
- **`evidence_refs`** = `list[EvidenceRef]`

## class `ArtifactDescriptor(ArtifactDescriptorCreate)`

- **`artifact_id`** = `StableId`
- **`workstream_id`** = `StableId`
- **`status`** = `ArtifactStatus`
- **`created_at`** = `datetime`

## class `ArtifactStatusTransitionRequest(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`status`** = `ArtifactStatus`

## class `ContinuationCheckpointUpsert(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`runtime_id`** = `StableId`
- **`last_event_sequence`** = `int`
- **`context_summary`** = `str`
- **`evidence_refs`** = `list[EvidenceRef]`

## class `ContinuationCheckpoint(ContinuationCheckpointUpsert)`

- **`checkpoint_id`** = `StableId`
- **`workstream_id`** = `StableId`
- **`updated_at`** = `datetime`

## class `TaskOriginWorkIntent(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`origin`** = `Literal['task']`
- **`task_id`** = `StableId`
- **`title`** = `Optional[str]`
- **`objective`** = `Optional[str]`

## class `GoalOriginWorkIntent(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`origin`** = `Literal['goal']`
- **`goal_id`** = `StableId`
- **`title`** = `str`
- **`objective`** = `str`
- **`anchor_task_description`** = `str`

## class `WorkIntentReceipt(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`receipt_id`** = `StableId`
- **`workstream_id`** = `StableId`
- **`task_id`** = `StableId`
- **`goal_id`** = `Optional[StableId]`
- **`newly_created`** = `bool`
- **`created_at`** = `datetime`

## class `GoalDetailProjection(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`goal`** = `GoalResponse`
- **`active_threads`** = `list[Workstream]`
- **`tasks`** = `list[ActionItemResponse]`
- **`progress_events`** = `list[GoalProgressEvent]`

## class `WorkstreamDetailProjection(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`workstream`** = `Workstream`
- **`recent_events`** = `list[WorkstreamEvent]`
- **`tasks`** = `list[ActionItemResponse]`
- **`artifacts`** = `list[ArtifactDescriptor]`
- **`checkpoints`** = `list[ContinuationCheckpoint]`

## class `TaskGoalLinkImport(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`task_id`** = `StableId`
- **`goal_id`** = `StableId`

## class `TaskGoalLinkImportRequest(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`links`** = `list[TaskGoalLinkImport]`

## class `TaskGoalLinkImportReport(BaseModel)`

- **`imported`** = `int`
- **`unchanged`** = `int`
- **`failed`** = `int`
- **`failure_task_ids`** = `list[StableId]`
