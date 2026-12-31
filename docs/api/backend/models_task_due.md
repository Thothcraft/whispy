# `models.task_due`

<small>`models/task_due.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/task_due.py)</small>

Task due precision shared by extraction, Candidates and task readers.

## class `TaskDue(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`
- **`kind`** = `Literal['none', 'date', 'instant', 'unresolved']`
- **`date`** = `Optional[str]`
- **`timezone`** = `Optional[str]`
- **`instant`** = `Optional[AwareDatetime]`
- **`expression`** = `Optional[str]`
- **`year_basis`** = `Optional[Literal['spoken', 'source_relative', 'next_future_occurrence']]`
- **`reason`** = `Optional[str]`

### `validate_precision(self)`

`@model_validator(mode='after')`

## class `ReminderIntent(BaseModel)`

Model annotation, validated against exact source turns before admission.

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`kind`** = `Literal['explicit_reminder', 'quoted', 'hypothetical', 'current_session', 'status', 'waiting_on']`
- **`due_expression`** = `Optional[str]`

## class `ReminderOrigin(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`
- **`policy_revision`** = `Literal['explicit-reminders-v1']`
- **`input_revision`** = `str`
- **`speaker_evidence_revision`** = `str`
- **`source_at`** = `Optional[AwareDatetime]`
- **`extracted_at`** = `AwareDatetime`
- **`review_reason`** = `Optional[Literal['owner_unresolved']]`
