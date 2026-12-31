# `database.batch_privacy_attempt`

<small>`database/batch_privacy_attempt.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_privacy_attempt.py)</small>

Bounded authorization decisions owned by one task attempt, never a process.

**`TOKEN_FIELD`** = `'memo_token'`

**`SCHEMA_FIELD`** = `'memo_schema'`

**`TOKEN_SCHEMA`** = `1`

**`CONVERSATION_AUTHORITY_FIELDS`** = `frozenset({'deleted', 'sync_merged_into', 'record_lane_owner', 'uses_custom_stt', 'private_cloud_sync_enabled'})`


## class `PrivacyAttempt`

### `__init__(self)`

### `get(self, key, token)`

### `forget(self, key)`

### `put(self, key, token, generation)`

### `owner_get(self, key)`

The owner's decision entry, or None; certified per use by the caller.

### `owner_put(self, key, entry)`

### `owner_forget(self, key)`

### `reset(self)`

### `close(self)`

## Functions

### `token_version(snapshot)`

Missing schema, malformed tokens or unknown server revisions never certify reuse.

### `current_attempt()`

### `batch_privacy_attempt()`

`@contextmanager`

Always start fresh, including nested job retries and reused executor threads.

run_blocking propagates contextvars. Closing also disables late executor
leaves that outlive cancellation of their owning async attempt.

### `scoped_privacy_attempt(lever_key: str)`

`@contextmanager`

Open a fresh attempt for one store call when none is current (lever bpp_attempt_scope).

The attempt memo only certifies reuse with the memo token read inside the
authorizing transaction, so an authority write (revoke/delete/purge) between two
decisions in this scope rotates the token and the next decision walks live. An
outer attempt, when present, is reused unchanged. Lever off: no-op.

### `with_batch_privacy_attempt(function)`
