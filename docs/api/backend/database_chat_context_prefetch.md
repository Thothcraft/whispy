# `database.chat_context_prefetch`

<small>`database/chat_context_prefetch.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/chat_context_prefetch.py)</small>

Bounded request-only snapshots and fresh, projected fences for shaped context.

**`RPC_SECONDS`** = `1.0`

**`FENCE_FIELDS`** = `['id', 'channel_link_id', 'link_generation', 'shaped_context_revision', 'chat_context_generation', 'active', 'uid', 'gen`


## Functions

### `no_retry()`

`@lru_cache(maxsize=1)`

### `load(messaging, uid, session_id)`

### `validate(messaging, uid, session_id, state, timeout)`

## Internal functions

### `_refs(messaging, uid, session_id, link_id)`

### `_batch(messaging, refs, timeout, *, fields = None)`

### `_guard(documents, uid, link_id)`

### `_fence(row, account, documents)`
