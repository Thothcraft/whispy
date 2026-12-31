# `utils.messaging.context`

<small>`utils/messaging/context.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/messaging/context.py)</small>

Shared bounded shaped context: epoch summary, immutable history, volatile final turn.

**`SUMMARY_CHARS`** = `2400`

**`DIGEST_CHARS`** = `3200`

**`SUMMARY_SOURCE_CHARS`** = `12000`

**`PREPARE_SECONDS`** = `0.15`

**`PREFETCH_SECONDS`** = `1.0`

**`FENCE_SECONDS`** = `0.15`

**`REFRESH_SECONDS`** = `60`

**`_REFRESHING`** = `set()`


## class `ContextPreparation`

Request-owned reads, started before setup and sampled independently at the mount.

### `__init__(self, uid, session_id, message_ids, *, store = None, timeout = PREFETCH_SECONDS)`

### `take(self, *, guard_error = None)`

Sample completed data; the fresh mount guard is checked separately.

### `async checked_take(self)`

### `async close(self)`

## Functions

### `context_surface()`

### `async measured(phase, operation, *, timeout = None)`

### `bounded_messages(messages)`

### `digest_text(rows)`

### `async refresh(uid, session_id, message_ids, *, store = None, summary = None, guard = None)`

Advance the summary only after all dropped source rows were incorporated.

The original messages remain searchable. Mutation generations invalidate derived summaries.
Source pages are scoped and bounded; model inputs are chunked. Only completed pages advance state.

### `degraded(error, *, phase = 'refresh')`

### `async preparation_scope(uid, session_id, message_ids)`

`@asynccontextmanager`

### `async take_prepared(uid, session_id)`

### `async prepare(uid, session_id, message_ids, *, store = None)`

Bounded direct-call seam; streaming callers prefetch through preparation_scope.

### `schedule_refresh(uid, session_id, message_ids)`

One tracked job per session, bounded global concurrency and independent deadline.

### `assemble(messages, *, runtime = None, timezone_name = 'UTC', request_context = None, summary = '', digest = '', explicit_cache = False, stable_prefix = '')`

## Internal functions

### `_prepared_result(state, digest, *, pending = False)`
