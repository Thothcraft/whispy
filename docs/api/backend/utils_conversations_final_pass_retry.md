# `utils.conversations.final_pass_retry`

<small>`utils/conversations/final_pass_retry.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/final_pass_retry.py)</small>

Speaker-only durable retries, delivered on the existing authenticated task edge.

## Functions

### `scope_key(conversation)`

### `enqueue(uid, conversation)`

### `resolve_direct(uid, conversation, *, resolve, on_persist)`

One serving obligation shared by synchronous and queued attempts.

Terminal direct results settle only after the caller's canonical persist.
A crashed caller retains leased custody for the existing sweeper.

### `run_only(uid, conversation_id, expected_scope)`

Reload current authority and CAS only identity fields; never process notes/effects.

### `consume(key, token, *, now = None)`

Claim/settle one wake. Duplicate tokens and live leases do no model work.

### `sweep(*, now)`

## Internal functions

### `_now()`

### `_store()`

### `_binding()`

### `_wake(key, row)`

### `_exists(key, row)`

### `_try_wake(key, row)`

### `_terminal(result)`

### `_custody_unavailable(error, phase)`

### `_report_terminal(store, key, row, result)`

### `_settle_claim(store, key, claim, result, *, now)`
