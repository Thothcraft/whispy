# `utils.task_intelligence.backend_capture`

<small>`utils/task_intelligence/backend_capture.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/task_intelligence/backend_capture.py)</small>

Backend conversation adapter for the shared capture policy.

## class `BackendCaptureSignals(BaseModel)`

- **`model_config`** = `ConfigDict(extra='forbid')`
- **`explicit_command`** = `bool`
- **`reminder_owner_review`** = `bool`
- **`clear_commitment`** = `bool`
- **`concrete_deliverable`** = `bool`
- **`direct_request`** = `bool`
- **`inferred_next_step`** = `bool`
- **`owner`** = `TaskOwner`
- **`public_broadcast`** = `bool`
- **`direct_mention`** = `bool`
- **`already_done`** = `bool`
- **`duplicate_of`** = `Optional[str]`
- **`refines_task`** = `Optional[str]`
- **`capture_confidence`** = `float`
- **`ownership_confidence`** = `float`

### `policy_signals(self) -> dict[str, Any]`

## class `BackendCaptureDecision`

Decorators: `dataclass(frozen=True)`

- **`policy`** = `CapturePolicyResult`
- **`candidate`** = `Optional[CandidateCreate]`

## Functions

### `adapt_backend_capture(task: TaskCreatePayload, *, evidence_ref: EvidenceRef, source_surface: str, signals: BackendCaptureSignals, goal_id: Optional[str] = None, workstream_id: Optional[str] = None) -> BackendCaptureDecision`
