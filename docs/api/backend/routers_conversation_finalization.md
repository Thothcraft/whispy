# `routers.conversation_finalization`

<small>`routers/conversation_finalization.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/routers/conversation_finalization.py)</small>

Protected Cloud Tasks worker for durable listen conversation finalization.

## Functions

### `async run_listen_finalization_job(request: Request, task_retry_count: int = Depends(verify_listen_finalization_cloud_tasks_oidc))`

`@router.post('/v1/conversation-finalization-jobs/run', include_in_schema=False)`

## Internal functions

### `_parse_task_payload(payload: Any) -> tuple[str, int] | None`

Accept exactly the opaque durable task schema, never credential fields.

### `async _retry_or_dead_letter(job_id: str, dispatch_generation: int, lease_epoch: int, task_retry_count: int, failed_attempts: int, reason: str) -> str`

Record a task failure; return the durable disposition of this delivery.

``'dead_letter'`` (terminal), ``'requeued'`` (the one delayed budget
requeue was granted; the exhausted task must still be ACKed or Cloud Tasks
would redeliver it into the parked row), or ``'conflict'``/``'retryable'``
(this delivery stays retryable).
