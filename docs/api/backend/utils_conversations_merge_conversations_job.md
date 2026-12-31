# `utils.conversations.merge_conversations_job`

<small>`utils/conversations/merge_conversations_job.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/merge_conversations_job.py)</small>

Lifecycle-owned durable merge coordinator; reconciliation survives mode-off.

## class `MergeLeaseLost(RuntimeError)`

## Functions

### `admit(uid: str, conversation_ids: list[str], reprocess: bool, *, firestore_client: Any = None) -> dict | None`

### `checkpoint(job_id: str, epoch: int, phase: str | None = None) -> None`

### `async run(job_id: str, generation: int | None = None) -> str`

### `reconcile(job_id: str, *, firestore_client: Any = None) -> str`

### `resume_source_cleanup(job: dict) -> bool`

Replay only sealed source cleanup: no transcription or paid notes call.
