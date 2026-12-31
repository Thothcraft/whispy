# `database.ports.workstreams`

<small>`database/ports/workstreams.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/ports/workstreams.py)</small>

Typed workstreams storage contracts, independent of SDK and wire models.

## class `WorkstreamStoreError(RuntimeError)`

## class `WorkstreamNotFoundError(WorkstreamStoreError)`

## class `WorkstreamConflictError(WorkstreamStoreError)`

## class `WorkstreamGenerationMismatchError(WorkstreamStoreError)`

## class `WorkstreamEntity(BaseModel)`

- **`model_config`** = `ConfigDict(extra='allow')`
- **`id`** = `str`
- **`workstream_id`** = `str`
- **`goal_id`** = `str | None`
- **`title`** = `str`
- **`status`** = `str | None`
- **`account_generation`** = `int`
- **`revision`** = `int`

## class `WorkstreamCreate(BaseModel)`

- **`data`** = `dict[str, Any]`

## class `WorkstreamUpdate(BaseModel)`

- **`data`** = `dict[str, Any]`

## class `WorkstreamEventEntity(BaseModel)`

- **`model_config`** = `ConfigDict(extra='allow')`
- **`event_id`** = `str`
- **`workstream_id`** = `str`
- **`sequence`** = `int`

## class `ArtifactDescriptorEntity(BaseModel)`

- **`model_config`** = `ConfigDict(extra='allow')`
- **`artifact_id`** = `str`
- **`workstream_id`** = `str`
- **`status`** = `str | None`

## class `ContinuationCheckpointEntity(BaseModel)`

- **`model_config`** = `ConfigDict(extra='allow')`
- **`checkpoint_id`** = `str`
- **`workstream_id`** = `str`

## class `WorkstreamsTx(Protocol)`

### `get(self, workstream_id: str) -> WorkstreamEntity | None`

### `create(self, draft: WorkstreamCreate, *, mutation_id: str | None = None) -> WorkstreamEntity`

### `update(self, workstream_id: str, patch: WorkstreamUpdate, *, idempotency_key: str, account_generation: int) -> WorkstreamEntity`

### `append_event(self, workstream_id: str, event: dict[str, Any], *, idempotency_key: str, account_generation: int) -> WorkstreamEventEntity`

### `create_artifact_descriptor(self, workstream_id: str, proposal: dict[str, Any], *, idempotency_key: str, account_generation: int) -> ArtifactDescriptorEntity`

### `transition_artifact_status(self, workstream_id: str, artifact_id: str, request: dict[str, Any], *, idempotency_key: str, account_generation: int) -> ArtifactDescriptorEntity`

### `upsert_continuation_checkpoint(self, workstream_id: str, checkpoint: dict[str, Any], *, idempotency_key: str, account_generation: int) -> ContinuationCheckpointEntity`

### `resolve_candidate(self, candidate: dict[str, Any], account_generation: int) -> dict[str, Any]`

### `resolve_work_intent(self, request: dict[str, Any], *, idempotency_key: str, account_generation: int) -> dict[str, Any]`

### `import_task_goal_links(self, request: dict[str, Any], *, idempotency_key: str, account_generation: int) -> dict[str, Any]`

## class `WorkstreamsRepo(WorkstreamsTx, Protocol)`

Standalone aggregate read views retain the serving module contracts.

### `list_open(self, *, limit: int = 500, account_generation: int | None = None) -> list[WorkstreamEntity]`

### `list_for_goal(self, goal_id: str, *, include_archived: bool = False, limit: int = 100) -> list[WorkstreamEntity]`

### `list_events(self, workstream_id: str, *, after_sequence: int = 0, limit: int = 100) -> list[WorkstreamEventEntity]`

### `list_artifact_descriptors(self, workstream_id: str, *, limit: int = 100) -> list[ArtifactDescriptorEntity]`

### `list_continuation_checkpoints(self, workstream_id: str) -> list[ContinuationCheckpointEntity]`

### `get_goal_detail(self, goal_id: str) -> dict[str, Any]`

### `get_workstream_detail(self, workstream_id: str) -> dict[str, Any]`

### `purge(self, space_id: str) -> int`
