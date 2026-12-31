# `utils.conversations.v3.triggers`

<small>`utils/conversations/v3/triggers.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/v3/triggers.py)</small>

Lightweight capture outbox and named-task trigger; no model or builder imports.

## Functions

### `mark_new(uid, row)`

### `committed_sync_assignment(uid, assigned, *, attempts = 3)`

Wake reconcile for a recording a batch projection created or appended to. Post-commit, never raises.

The assignment and its receipt are durable, so a failure must not replay the unit. A created
recording is already stored v3_pending (``mark_new``) and the sweep finds it. An append owes its
reconcile only through ``changed``'s ``mark_pending``, so that write is retried; if every attempt
fails the append waits for the owner's next change, and the degraded branch is counted.

### `task_base()`

### `enqueue(uid, *, at = None, manual_end_id = None)`

### `changed(uid, cid, *, manual_end = False)`

## Internal functions

### `_mark_resolved(uid, row)`

`@set_data_protection_level(data_arg_name='row')`
