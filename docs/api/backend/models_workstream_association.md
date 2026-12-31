# `models.workstream_association`

<small>`models/workstream_association.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/workstream_association.py)</small>

Versioned workflow association and recurrence-consumption contracts.

## class `AssociationEvidence(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`
- **`evidence_id`** = `StableId`
- **`summary`** = `str`
- **`evidence_refs`** = `list[EvidenceRef]`

## class `AssociationCandidateView(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`
- **`workstream_id`** = `StableId`
- **`objective`** = `str`
- **`current_state_summary`** = `str`

## class `AssociationAdjudicationInput(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`
- **`schema_version`** = `Literal[1]`
- **`policy_version`** = `Literal['association.v1']`
- **`evidence_summary`** = `str`
- **`candidates`** = `list[AssociationCandidateView]`

## class `AssociationReason(str, Enum)`

- **`selected`** = `'selected'`
- **`no_match`** = `'no_match'`
- **`immaterial`** = `'immaterial'`
- **`ambiguous`** = `'ambiguous'`
- **`model_unavailable`** = `'model_unavailable'`

## class `AssociationJudgment(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`
- **`schema_version`** = `Literal[1]`
- **`policy_version`** = `Literal['association.v1']`
- **`workstream_id`** = `Optional[StableId]`
- **`material`** = `bool`
- **`reason`** = `AssociationReason`
- **`event_summary`** = `Optional[str]`

### `validate_selection(self)`

`@model_validator(mode='after')`

## class `AssociationOutcomeKind(str, Enum)`

- **`workflow_disabled`** = `'workflow_disabled'`
- **`no_candidates`** = `'no_candidates'`
- **`no_match`** = `'no_match'`
- **`immaterial`** = `'immaterial'`
- **`minimization_rejected`** = `'minimization_rejected'`
- **`would_append`** = `'would_append'`
- **`appended`** = `'appended'`

## class `AssociationOutcome(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`
- **`outcome`** = `AssociationOutcomeKind`
- **`retrieved_candidate_ids`** = `list[StableId]`
- **`hydrated_candidate_ids`** = `list[StableId]`
- **`workstream_id`** = `Optional[StableId]`
- **`event_id`** = `Optional[StableId]`
- **`judgment_reason`** = `Optional[AssociationReason]`
- **`policy_version`** = `Literal['association.v1']`

## class `WorkstreamIndexRebuildReport(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`
- **`uid`** = `str`
- **`index_version`** = `Literal['workstream-association-v2']`
- **`source_count`** = `int`
- **`indexed_count`** = `int`
- **`failed_workstream_ids`** = `list[StableId]`

## class `RecurrenceOutcomeKind(str, Enum)`

- **`workflow_disabled`** = `'workflow_disabled'`
- **`below_threshold`** = `'below_threshold'`
- **`would_create`** = `'would_create'`
- **`candidate_created`** = `'candidate_created'`

## class `RecurrenceConsumptionOutcome(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`
- **`outcome`** = `RecurrenceOutcomeKind`
- **`signal_id`** = `StableId`
- **`candidate_id`** = `Optional[StableId]`
- **`idempotency_key`** = `Optional[StableId]`

## class `RecurrenceInboxStatus(str, Enum)`

- **`pending`** = `'pending'`
- **`completed`** = `'completed'`

## class `RecurrenceInboxReceipt(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`
- **`receipt_id`** = `StableId`
- **`loop_key`** = `StableId`
- **`account_generation`** = `int`
- **`status`** = `RecurrenceInboxStatus`
- **`signal`** = `CanonicalRecurrenceSignal`
- **`attempts`** = `int`
- **`last_outcome`** = `Optional[RecurrenceOutcomeKind]`
- **`last_error_code`** = `Optional[StableId]`
- **`created_at`** = `datetime`
- **`updated_at`** = `datetime`
