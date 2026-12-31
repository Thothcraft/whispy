# `utils.memory.rejected_memory_feedback`

<small>`utils/memory/rejected_memory_feedback.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/rejected_memory_feedback.py)</small>

Bounded, sensitivity-safe owner-rejection feedback for memory prompts.

**`REJECTED_MEMORY_FEEDBACK_QUERY_LIMIT`** = `8`

**`REJECTED_MEMORY_FEEDBACK_SCAN_LIMIT`** = `24`

**`REJECTED_MEMORY_FEEDBACK_ITEM_MAX_CHARS`** = `180`

**`REJECTED_MEMORY_FEEDBACK_TOTAL_MAX_CHARS`** = `1600`

**`REJECTED_MEMORY_FEEDBACK_MAX_AGE`** = `timedelta(days=30)`

**`REJECTED_MEMORY_FEEDBACK_CACHE_TTL_SECONDS`** = `300`

**`REJECTED_MEMORY_FEEDBACK_CACHE_MAX_USERS`** = `4096`


## class `RejectedMemoryFeedback`

Decorators: `dataclass(frozen=True)`

- **`memory_id`** = `str`
- **`content`** = `str`
- **`updated_at`** = `datetime`

## Functions

### `clear_rejected_memory_feedback_cache(uid: str | None = None) -> None`

Invalidate prompt-safe rejection examples for one owner or every owner.

### `bound_rejected_memory_examples(examples: Sequence[str]) -> Tuple[str, ...]`

Normalize and hard-bound negative-example text before prompt assembly.

### `get_recent_rejected_memory_examples(uid: str, *, db_client: Any, now: datetime | None = None) -> Tuple[str, ...]`

Return only the bounded prompt text for L1 extraction.

### `get_recent_rejected_memory_feedback(uid: str, *, db_client: Any, now: datetime | None = None) -> Tuple[RejectedMemoryFeedback, ...]`

Return newest prompt-eligible owner rejections through one bounded indexed query.

Only already-filtered, non-restricted text enters the short process-local cache.
Callers own fail-open behavior so feedback-read failures remain observable.

## Internal functions

### `_snapshot_payload(snapshot: Any) -> Dict[str, Any]`

### `_is_prompt_eligible_rejection(item: MemoryItem, *, uid: str, cutoff: datetime) -> bool`
