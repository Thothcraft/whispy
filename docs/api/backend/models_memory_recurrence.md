# `models.memory_recurrence`

<small>`models/memory_recurrence.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/memory_recurrence.py)</small>

Neutral canonical-memory recurrence signal consumed by workflow orchestration.

## class `CanonicalRecurrenceSignal(BaseModel)`

A repeated unresolved open loop observed during canonical consolidation.

The memory domain may emit this evidence contract, but it never writes a
Candidate or workstream. Workflow owns qualification and mutation.

- **`model_config`** = `ConfigDict(extra='forbid', frozen=True)`
- **`signal_id`** = `StableId`
- **`title`** = `str`
- **`objective`** = `str`
- **`anchor_task_description`** = `str`
- **`occurrence_count`** = `int`
- **`distinct_day_count`** = `int`
- **`unresolved`** = `bool`
- **`confidence`** = `float`
- **`first_seen_at`** = `AwareDatetime`
- **`last_seen_at`** = `AwareDatetime`
- **`evidence_refs`** = `list[EvidenceRef]`

### `validate_canonical_memory_evidence(cls, refs: list[EvidenceRef]) -> list[EvidenceRef]`

`@field_validator('evidence_refs')` `@classmethod`

### `validate_temporal_consistency(self)`

`@model_validator(mode='after')`

### `stable_loop_key(self) -> str`

`@property`

Canonical identity anchored to the first-seen evidence, not model wording.
