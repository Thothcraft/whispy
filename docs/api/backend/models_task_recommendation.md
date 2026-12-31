# `models.task_recommendation`

<small>`models/task_recommendation.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/task_recommendation.py)</small>

Canonical feedback, attention, and What Matters Now contracts.

## class `RecommendationSubjectKind(str, Enum)`

- **`candidate`** = `'candidate'`
- **`task`** = `'task'`
- **`workstream`** = `'workstream'`
- **`artifact`** = `'artifact'`
- **`decision`** = `'decision'`
- **`agent_open_loop`** = `'agent_open_loop'`

## class `FeedbackSubjectKind(str, Enum)`

- **`candidate`** = `'candidate'`
- **`task`** = `'task'`
- **`workstream`** = `'workstream'`
- **`artifact`** = `'artifact'`
- **`decision`** = `'decision'`

## class `InterventionSurface(str, Enum)`

- **`suggested`** = `'suggested'`
- **`what_matters_now`** = `'what_matters_now'`

## class `ContextMatchSignal(str, Enum)`

- **`app`** = `'app'`
- **`person`** = `'person'`
- **`document`** = `'document'`
- **`meeting`** = `'meeting'`
- **`free_time`** = `'free_time'`
- **`dependency`** = `'dependency'`
- **`agent`** = `'agent'`

## class `OpenLoopKind(str, Enum)`

- **`task`** = `'task'`
- **`artifact`** = `'artifact'`
- **`decision`** = `'decision'`
- **`approval`** = `'approval'`
- **`external_wait`** = `'external_wait'`

## class `OpenLoopStatus(str, Enum)`

- **`open`** = `'open'`
- **`blocked`** = `'blocked'`
- **`awaiting_user`** = `'awaiting_user'`
- **`awaiting_external`** = `'awaiting_external'`

## class `DeterministicFacts(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`
- **`days_to_due`** = `Optional[float]`
- **`someone_blocked`** = `bool`
- **`has_concrete_next_action`** = `bool`
- **`focused_goal_linked`** = `bool`
- **`context_match_signals`** = `list[ContextMatchSignal]`
- **`capture_confidence`** = `float`

### `require_unique_context_signals(self)`

`@model_validator(mode='after')`

## class `ShortlistEligibility(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`
- **`open`** = `bool`
- **`unexpired`** = `bool`
- **`passes_recommendation_gates`** = `bool`
- **`recent_material_activity`** = `bool`
- **`inside_due_window`** = `bool`

## class `Recommendation(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`intervention_id`** = `StableId`
- **`output_version`** = `StableId`
- **`subject_kind`** = `RecommendationSubjectKind`
- **`subject_id`** = `StableId`
- **`feedback_subject_kind`** = `FeedbackSubjectKind`
- **`feedback_subject_id`** = `StableId`
- **`destination_task_id`** = `Optional[StableId]`
- **`destination_workstream_id`** = `Optional[StableId]`
- **`headline`** = `str`
- **`why_now`** = `str`
- **`goal_or_workstream_label`** = `Optional[str]`
- **`recommended_action`** = `str`
- **`alternative_action`** = `Optional[str]`
- **`evidence_preview`** = `str`
- **`evidence_refs`** = `list[EvidenceRef]`
- **`dedupe_key`** = `StableId`
- **`expires_at`** = `AwareDatetime`

## class `WhatMattersNowProjection(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`schema_version`** = `Literal[1]`
- **`evaluation_id`** = `StableId`
- **`output_version`** = `StableId`
- **`material_version`** = `StableId`
- **`generated_at`** = `AwareDatetime`
- **`expires_at`** = `AwareDatetime`
- **`recommendations`** = `list[Recommendation]`

## class `FeedbackCreate(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`subject_kind`** = `FeedbackSubjectKind`
- **`subject_id`** = `StableId`
- **`intervention_id`** = `Optional[StableId]`
- **`action`** = `TaskIntelligenceFeedbackAction`
- **`reason`** = `Optional[TaskIntelligenceFeedbackReason]`
- **`context_snapshot_hash`** = `Optional[str]`
- **`later_until`** = `Optional[AwareDatetime]`

### `validate_action(self)`

`@model_validator(mode='after')`

## class `InterventionCreate(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`surface`** = `InterventionSurface`
- **`subject_kind`** = `FeedbackSubjectKind`
- **`subject_id`** = `StableId`
- **`dedupe_key`** = `StableId`
- **`evidence_refs`** = `list[EvidenceRef]`
- **`expires_at`** = `AwareDatetime`

## class `InterventionRecord(InterventionCreate)`

- **`intervention_id`** = `StableId`
- **`attribution_chain_id`** = `StableId`
- **`created_at`** = `AwareDatetime`

## class `FeedbackRecord(FeedbackCreate)`

- **`feedback_id`** = `StableId`
- **`attribution_chain_id`** = `StableId`
- **`created_at`** = `AwareDatetime`
- **`dedupe_key`** = `Optional[StableId]`
- **`proposed_completion`** = `bool`
- **`proposed_completion_candidate_id`** = `Optional[StableId]`

## class `OutcomeCreate(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`attribution_chain_id`** = `StableId`
- **`subject_kind`** = `FeedbackSubjectKind`
- **`subject_id`** = `StableId`
- **`outcome_code`** = `TaskIntelligenceOutcomeCode`

## class `OutcomeRecord(OutcomeCreate)`

- **`outcome_id`** = `StableId`
- **`occurred_at`** = `AwareDatetime`

## class `NormalizedContextMatch(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`
- **`subject_kind`** = `RecommendationSubjectKind`
- **`subject_id`** = `StableId`
- **`signals`** = `list[ContextMatchSignal]`

### `require_unique_signals(self)`

`@model_validator(mode='after')`

## class `NormalizedContextSnapshot(BaseModel)`

A bounded local match result; raw local context has no field to enter through.

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`schema_version`** = `Literal[1]`
- **`device_id`** = `StableId`
- **`snapshot_id`** = `StableId`
- **`matches`** = `list[NormalizedContextMatch]`
- **`generated_at`** = `AwareDatetime`
- **`expires_at`** = `AwareDatetime`

## class `OpenLoopDescriptor(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`
- **`loop_id`** = `StableId`
- **`kind`** = `OpenLoopKind`
- **`subject_id`** = `StableId`
- **`status`** = `OpenLoopStatus`
- **`next_action_code`** = `StableId`
- **`blocking_on_id`** = `Optional[StableId]`
- **`updated_at`** = `AwareDatetime`

## class `OpenLoopSnapshot(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`schema_version`** = `Literal[1]`
- **`device_id`** = `StableId`
- **`owner`** = `StableId`
- **`runtime_id`** = `StableId`
- **`workstream_id`** = `StableId`
- **`conversation_id`** = `StableId`
- **`context_packet_version`** = `StableId`
- **`checkpoint_ref`** = `Optional[StableId]`
- **`open_loop_snapshot`** = `list[OpenLoopDescriptor]`
- **`generated_at`** = `AwareDatetime`
- **`expires_at`** = `AwareDatetime`

## class `EvaluationRequest(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`device_id`** = `Optional[StableId]`
- **`material_hint`** = `Optional[StableId]`

## class `DecisionRecord(BaseModel)`

Debug-only audit record. It intentionally contains no prompt or model reasoning.

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`evaluation_id`** = `StableId`
- **`subject_kind`** = `RecommendationSubjectKind`
- **`subject_id`** = `StableId`
- **`shortlist_ids`** = `list[StableId]`
- **`facts_snapshot`** = `DeterministicFacts`
- **`eligibility`** = `ShortlistEligibility`
- **`prompt_version`** = `StableId`
- **`policy_version`** = `StableId`
- **`fact_definition_version`** = `StableId`
- **`model_version`** = `StableId`
- **`decision_summary`** = `str`
- **`reason_codes`** = `list[str]`
- **`evidence_refs`** = `list[EvidenceRef]`
- **`final_output_ref`** = `StableId`
- **`evaluated_at`** = `AwareDatetime`
- **`expires_at`** = `AwareDatetime`

## class `DecisionDebugProjection(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`projection`** = `WhatMattersNowProjection`
- **`decisions`** = `list[DecisionRecord]`

## class `SnapshotReceipt(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`snapshot_id`** = `StableId`
- **`replaced`** = `bool`
- **`expires_at`** = `datetime`
