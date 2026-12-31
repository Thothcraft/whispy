# `services.conversation_keyframes`

<small>`services/conversation_keyframes.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/services/conversation_keyframes.py)</small>

Durable, metadata-only bridge from desktop finalization to one keyframe.

Finalization writes an outbox row before it completes. Screen sync reconciles
that row after persisting capture metadata, so offline/restarted clients do not
lose the request and text finalization never waits for pixels.

**`_COLLECTION`** = `'conversation_keyframe_jobs'`

**`_MAX_CANDIDATES`** = `500`

**`_MAX_CANDIDATE_PAGES`** = `10`

**`_JOB_RETENTION`** = `timedelta(days=7)`


## Functions

### `ensure_conversation_keyframe_job(uid: str, conversation: Any, *, firestore_client: Any | None = None) -> bool`

Persist one idempotent desktop keyframe intent; return whether eligible.

### `reconcile_conversation_keyframe_jobs(uid: str, *, device_id: str, account_generation: int, device_retention_seconds: int | None = None, firestore_client: Any | None = None, limit: int = 16) -> int`

Select and enqueue one deterministic eligible frame for pending jobs.

### `prune_expired_conversation_keyframe_jobs(uid: str, *, firestore_client: Any | None = None, now: datetime | None = None, limit: int = 32) -> int`

Delete bounded expired operational intents, independent of rollout.

Attached conversation evidence lives in the permanent photo/request rows,
not in this delivery intent. Expiring an unsatisfied or already-requested
intent therefore bounds dark/disabled metadata without shortening an
attached image's conversation lifetime.

## Internal functions

### `_utc(value: datetime) -> datetime`

### `_select_screen_winner(screens: list[Any]) -> tuple[Any, str, int | None] | None`

Select from a newest-first page, using only locally admitted captures.

### `_select_screen_pages(fetch_page: Callable[[Any | None], list[Any]]) -> tuple[tuple[Any, str, int | None] | None, bool]`

Page past ineligible prefixes; return selection and bound exhaustion.
