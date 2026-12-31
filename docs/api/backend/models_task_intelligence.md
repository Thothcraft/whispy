# `models.task_intelligence`

<small>`models/task_intelligence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/task_intelligence.py)</small>

Stable task-intelligence contracts shared by rollout and telemetry code.

## class `TaskWorkflowMode(str, Enum)`

- **`off`** = `'off'`
- **`shadow`** = `'shadow'`
- **`write`** = `'write'`
- **`read`** = `'read'`

## class `TaskIntelligenceEventType(str, Enum)`

- **`candidate_captured`** = `'candidate_captured'`
- **`candidate_resolved`** = `'candidate_resolved'`
- **`intervention_presented`** = `'intervention_presented'`
- **`feedback_recorded`** = `'feedback_recorded'`
- **`outcome_recorded`** = `'outcome_recorded'`

## class `TaskIntelligenceSourceClass(str, Enum)`

- **`manual`** = `'manual'`
- **`conversation`** = `'conversation'`
- **`screen`** = `'screen'`
- **`agent`** = `'agent'`
- **`integration`** = `'integration'`
- **`import_share`** = `'import_share'`
- **`recurrence`** = `'recurrence'`

## class `TaskIntelligenceConfidenceBand(str, Enum)`

- **`low`** = `'low'`
- **`medium`** = `'medium'`
- **`high`** = `'high'`
- **`explicit`** = `'explicit'`

## class `TaskIntelligenceResolutionCode(str, Enum)`

- **`accepted`** = `'accepted'`
- **`rejected`** = `'rejected'`
- **`expired`** = `'expired'`

## class `TaskIntelligenceFeedbackAction(str, Enum)`

- **`do_now`** = `'do_now'`
- **`later`** = `'later'`
- **`dismiss`** = `'dismiss'`
- **`accept_candidate`** = `'accept_candidate'`
- **`edit`** = `'edit'`
- **`complete`** = `'complete'`

## class `TaskIntelligenceFeedbackReason(str, Enum)`

- **`already_handled`** = `'already_handled'`
- **`not_mine`** = `'not_mine'`
- **`not_useful`** = `'not_useful'`

## class `TaskIntelligenceOutcomeCode(str, Enum)`

- **`task_completed`** = `'task_completed'`
- **`artifact_approved`** = `'artifact_approved'`
- **`artifact_delivered`** = `'artifact_delivered'`
- **`decision_resolved`** = `'decision_resolved'`
- **`agent_output_applied`** = `'agent_output_applied'`
- **`workstream_advanced`** = `'workstream_advanced'`

## class `TaskIntelligenceRolloutDecision(BaseModel)`

Universal task decision for one authenticated account.

The ``memory_cohort_eligible`` field is retained as a released-wire
compatibility diagnostic. It is deliberately constant and is never used
to derive any task authority.

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`
- **`uid`** = `str`
- **`workflow_mode`** = `TaskWorkflowMode`
- **`memory_cohort_eligible`** = `Literal[True]`
- **`account_generation`** = `int`
- **`legacy_reads_authoritative`** = `bool`
- **`legacy_writes_enabled`** = `bool`
- **`intelligence_evaluation_enabled`** = `bool`
- **`canonical_sidecar_writes_enabled`** = `bool`
- **`canonical_reads_authoritative`** = `bool`
- **`compatibility_projection_required`** = `bool`
- **`intelligence_product_enabled`** = `bool`

## class `TaskWorkflowControl(BaseModel)`

Persisted workflow metadata for legacy records and operational history.

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`
- **`workflow_mode`** = `TaskWorkflowMode`
- **`account_generation`** = `int`

### `strip_retired_chat_first_flag(cls, value)`

`@model_validator(mode='before')` `@classmethod`

Accept historic control documents without retaining a dormant gate.

### `persisted_payload(self) -> dict[str, object]`

Return the exact Firestore control-record shape, excluding derived API state.

## class `TaskIntelligenceAttributionEvent(BaseModel)`

Privacy-safe attribution envelope.

The absence of a free-form metadata/content field is intentional. Analytics
stores stable identifiers and bounded enums only; private task or evidence
content remains in its authoritative product domain.

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`
- **`schema_version`** = `Literal[1]`
- **`event_id`** = `StableId`
- **`event_type`** = `TaskIntelligenceEventType`
- **`source_class`** = `TaskIntelligenceSourceClass`
- **`confidence_band`** = `Optional[TaskIntelligenceConfidenceBand]`
- **`attribution_chain_id`** = `Optional[StableId]`
- **`intervention_id`** = `Optional[StableId]`
- **`candidate_id`** = `Optional[StableId]`
- **`task_id`** = `Optional[StableId]`
- **`workstream_id`** = `Optional[StableId]`
- **`artifact_id`** = `Optional[StableId]`
- **`decision_id`** = `Optional[StableId]`
- **`resolution_code`** = `Optional[TaskIntelligenceResolutionCode]`
- **`feedback_action`** = `Optional[TaskIntelligenceFeedbackAction]`
- **`feedback_reason`** = `Optional[TaskIntelligenceFeedbackReason]`
- **`outcome_code`** = `Optional[TaskIntelligenceOutcomeCode]`
- **`occurred_at`** = `AwareDatetime`

### `require_event_specific_linkage(self)`

`@model_validator(mode='after')`
