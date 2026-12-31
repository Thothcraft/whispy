# `utils.memory.required_intake`

<small>`utils/memory/required_intake.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/memory/required_intake.py)</small>

One bounded Flex attempt after capture; Dream owns deferred attempts.

The shared processor owns revision leases, admission receipts, retry backoff,
source/privacy fences and idempotency. Capture must never roll back on failure.

**`INLINE_SKIP_REASONS`** = `frozenset({'memory_not_found', 'not_pending_required_processing', 'account_generation_changed', 'writer_mode_owned', 'ne`

**`INLINE_REASON_TOKENS`** = `INLINE_SKIP_REASONS | {'processed', 'flex_deferred', 'failed', 'unclassified'}`


## Functions

### `source_revisions(uid, item, *, db_client)`

### `capture_budget()`

`@contextmanager`

A batch shares one inline deadline; stragglers remain durable.

### `normalize(item, *, request_timeout = policy.INLINE_TIMEOUT_SECONDS)`

### `result_guard(deadline)`

### `normalize_at_dispatch(item, *, db_client, deadline, request_timeout = None)`

Re-admit in the actual model worker, after any executor queue wait.

### `bounded_normalize(item, *, deadline, db_client)`

### `inline_reason(result) -> str`

### `record_deferred(error = None)`

### `after_capture(uid, item: MemoryItem, *, db_client)`

Call only after canonical apply commits. Historical replays stay gated.

### `register_capture_view(uid, item, view, invalidate)`

Keep the returned single/batch API view current after deferred DB IO.

### `async after_capture_async(uid, item, *, db_client, deadline, views = None)`

DB claim, pure model wait and DB settlement use distinct executor leaves.

### `async retry_owner(uid, *, db_client = None, now = None)`

Retry fresh stragglers; never let an old backlog consume the page.

### `async retry_due_owners(owners, *, complete_owner = None)`

Bound the sweep, keep DB threads free during model waits, retain due rows.

### `async retry_sweep(*, limit = 4990, complete_owner = None)`

## Internal functions

### `_assert_dispatch_current(item, *, db_client, deadline)`

### `_refresh_views(uid, memory_id, views, client)`
