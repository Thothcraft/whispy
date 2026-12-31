# `models.pending_work`

<small>`models/pending_work.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/models/pending_work.py)</small>

Wire contracts for the owner-scoped processing projection and recovery API.

## class `PendingWorkItem(BaseModel)`

- **`id`** = `str`
- **`kind`** = `Literal['conversation', 'sync_job']`
- **`state`** = `Literal['queued', 'transcribing', 'summarizing']`
- **`conversation_ids`** = `list[str]`
- **`home_step`** = `str | None`
- **`recording_count`** = `int`
- **`started_at`** = `datetime | None`
- **`duration_seconds`** = `float`
- **`updated_at`** = `datetime | None`

## class `PendingWorkSnapshot(BaseModel)`

- **`enabled`** = `bool`
- **`home_processing_today`** = `bool`
- **`items`** = `list[PendingWorkItem]`
- **`attention_unseen_count`** = `int`

## class `AttentionRetryStatus(BaseModel)`

- **`state`** = `Literal['none', 'in_progress', 'succeeded', 'failed']`
- **`operation_id`** = `str | None`

## class `AttentionItem(BaseModel)`

- **`id`** = `str`
- **`kind`** = `Literal['conversation_summary_failed']`
- **`conversation_id`** = `str`
- **`title`** = `str | None`
- **`started_at`** = `datetime | None`
- **`duration_seconds`** = `float`
- **`failure_code`** = `str`
- **`retryable`** = `bool`
- **`created_at`** = `datetime`
- **`seen`** = `bool`
- **`retry`** = `AttentionRetryStatus`

## class `AttentionItemsPage(BaseModel)`

- **`enabled`** = `bool`
- **`items`** = `list[AttentionItem]`
- **`unseen_count`** = `int`

## class `AttentionRetryResponse(BaseModel)`

- **`operation_id`** = `str`
- **`state`** = `Literal['in_progress', 'succeeded', 'failed']`

## class `AttentionRetryAllOperation(AttentionRetryResponse)`

- **`id`** = `str`

## class `AttentionRetryAllResponse(BaseModel)`

- **`operations`** = `list[AttentionRetryAllOperation]`

## class `RetryAllRequest(BaseModel)`

- **`idempotency_key`** = `str`

## class `SeenRequest(BaseModel)`

- **`ids`** = `list[str]`
- **`all`** = `bool`
