# `utils.other.daily_summary_budget`

<small>`utils/other/daily_summary_budget.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/other/daily_summary_budget.py)</small>

Bounding primitives for the daily-summary notifications job (#12530).

The daily-summary cron is a Cloud Run Job with a hard 600s task timeout. Two
unbounded quantities used to make it unsurvivable:

1. **Per-user input.** ``generate_comprehensive_daily_summary`` renders *every*
   conversation of the user's day into one prompt. A heavy day overflowed the
   model context window (observed ~290k tokens against a 272k limit), which
   raised a provider 400 every single day for the same account.
2. **Job scope.** Every execution restarted the hour groups from the beginning,
   so whoever sat past the 600s mark was never reached — a silent, permanent
   tail loss rather than a visible failure.

This module holds the two bounds, kept out of ``utils/other/notifications.py``
so they are unit-testable without importing the job's dependency graph:

* ``select_conversations_within_budget`` — most-recent-first selection under a
  rendered-character budget.
* ``read_job_cursor`` / ``write_job_cursor`` / ``clear_job_cursor`` — a
  fail-soft Redis checkpoint so the next execution resumes at the unfinished
  tail instead of re-walking the head.

Every Redis helper here is *synchronous* and must be called through
``run_blocking(db_executor, ...)`` from async code.

**`JOB_CURSOR_TTL_SECONDS`** = `60 * 60 * 2`

**`JOB_CURSOR_KEY`** = `'daily_summary_job_cursor'`

**`DEFAULT_MAX_HISTORY_CHARS`** = `360000`

**`_CURSOR_HOUR`** = `'hour'`

**`_CURSOR_UID`** = `'uid'`

**`T`** = `TypeVar('T')`


## class `BoundedConversations(NamedTuple)`

Result of applying the per-user input bound.

- **`conversations`** = `List[Any]`
- **`dropped`** = `int`
- **`rendered_chars`** = `int`

### `truncated(self) -> bool`

`@property`

## class `DeferredTokens(NamedTuple)`

Legacy token already read with the owner; only device tokens remain unread.

- **`legacy_token`** = `Optional[str]`

## Functions

### `select_conversations_within_budget(conversations: Sequence[Any], max_chars: int, render: Optional[Callable[[Any], str]] = None) -> BoundedConversations`

Keep the most recent conversations that fit inside ``max_chars``.

The summary prompt is built from the *whole* day, so a user with an
exceptional day could exceed the model's context window and get a provider
400 forever. Selection is most-recent-first (the part of the day a recap is
actually about), and the kept conversations are returned in their original
chronological order so the prompt's ``Conversation #N`` numbering and the
generator's id map stay consistent.

The first conversation is always kept: a single oversized conversation must
still produce a summary attempt rather than an empty prompt.

### `job_cursor_key() -> str`

Checkpoint key for the daily-summary job. Stable across hour rollovers.

### `make_cursor(target_hour: Optional[int], uid: Optional[str], cohort_utc: Optional[datetime] = None) -> Dict[str, Any]`

### `cursor_cohort_utc(cursor: Optional[Dict[str, Any]]) -> Optional[datetime]`

Old checkpoints have no instant; malformed or naive timestamps are ignored.

### `cursor_retry_only(cursor: Optional[Dict[str, Any]]) -> bool`

True when the saved cohort was fully walked and only failed recipients remain.

### `cursor_hour(cursor: Optional[Dict[str, Any]]) -> Optional[int]`

### `cursor_uid(cursor: Optional[Dict[str, Any]]) -> Optional[str]`

### `rotate_to(items: Sequence[T], start: Optional[T]) -> List[T]`

Rotate ``items`` so it begins at ``start`` (identity by equality).

Rotation rather than slicing: the unfinished tail is served first, but the
head is still covered in the same pass, so no user is systematically
starved and a stale cursor cannot strand anyone.

### `read_job_cursor(key: str) -> Optional[Dict[str, Any]]`

Read the checkpoint. Never raises — a Redis outage just means no resume.

### `write_job_cursor(key: str, cursor: Dict[str, Any], ttl: int = JOB_CURSOR_TTL_SECONDS) -> None`

Persist the checkpoint. Never raises — losing it only costs a re-walk.

### `clear_job_cursor(key: str) -> None`

Drop the checkpoint after a full pass. Never raises.

## Internal functions

### `_sort_key(conversation: Any) -> datetime`

Recency key that tolerates naive datetimes and missing fields.

### `_default_render(conversation: Any) -> str`

### `_redis_client() -> Any`
