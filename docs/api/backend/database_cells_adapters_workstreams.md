# `database.cells.adapters.workstreams`

<small>`database/cells/adapters/workstreams.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/cells/adapters/workstreams.py)</small>

Cell-backed workstreams domain operations; writes use the shared cell flush.

## class `CellWorkstreams(WorkflowRepo)`

- **`domain`** = `'workstreams'`
- **`entity_type`** = `WorkstreamEntity`
- **`collection`** = `'workstreams'`
- **`generation_error`** = `WorkstreamGenerationMismatchError`

### `get(self, workstream_id: str) -> WorkstreamEntity | None`

`@atomic`

### `create(self, draft: WorkstreamCreate, *, mutation_id: str | None = None) -> WorkstreamEntity`

`@atomic`

### `list_open(self, *, limit: int = 500, account_generation: int | None = None) -> list[WorkstreamEntity]`

`@atomic`

### `list_for_goal(self, goal_id: str, *, include_archived: bool = False, limit: int = 100) -> list[WorkstreamEntity]`

`@atomic`

### `update(self, workstream_id: str, patch: WorkstreamUpdate, *, idempotency_key: str, account_generation: int) -> WorkstreamEntity`

`@atomic`

### `append_event(self, workstream_id: str, event: dict[str, Any], *, idempotency_key: str, account_generation: int) -> WorkstreamEventEntity`

`@atomic`

### `list_events(self, workstream_id: str, *, after_sequence: int = 0, limit: int = 100) -> list[WorkstreamEventEntity]`

`@atomic`

### `create_artifact_descriptor(self, workstream_id: str, proposal: dict[str, Any], *, idempotency_key: str, account_generation: int) -> ArtifactDescriptorEntity`

`@atomic`

### `transition_artifact_status(self, workstream_id: str, artifact_id: str, request: dict[str, Any], *, idempotency_key: str, account_generation: int) -> ArtifactDescriptorEntity`

`@atomic`

### `list_artifact_descriptors(self, workstream_id: str, *, limit: int = 100) -> list[ArtifactDescriptorEntity]`

`@atomic`

### `upsert_continuation_checkpoint(self, workstream_id: str, checkpoint: dict[str, Any], *, idempotency_key: str, account_generation: int) -> ContinuationCheckpointEntity`

`@atomic`

### `list_continuation_checkpoints(self, workstream_id: str) -> list[ContinuationCheckpointEntity]`

`@atomic`

### `resolve_candidate(self, candidate: dict[str, Any], account_generation: int) -> dict[str, Any]`

`@atomic`

### `resolve_work_intent(self, request: dict[str, Any], *, idempotency_key: str, account_generation: int) -> dict[str, Any]`

`@atomic`

### `import_task_goal_links(self, request: dict[str, Any], *, idempotency_key: str, account_generation: int) -> dict[str, Any]`

`@atomic`

### `get_goal_detail(self, goal_id: str) -> dict[str, Any]`

`@atomic`

### `get_workstream_detail(self, workstream_id: str) -> dict[str, Any]`

`@atomic`

### `purge(self, space_id: str) -> int`

`@atomic`

**Internal methods**

### `_require(self, workstream_id, generation)`

### `_event(self, workstream_id, event)`
