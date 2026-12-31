# `utils.messaging.app_awareness`

<small>`utils/messaging/app_awareness.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/messaging/app_awareness.py)</small>

Opt-in app-side continuity. Off-cohort mobile never calls this module's IO.

## Functions

### `async prepare(uid, session, messages, principal, *, store = None, token = None)`

### `async record(store, uid, session_id, message)`

### `acquire(uid)`

Admit the enabled app surface before quota or message persistence.
