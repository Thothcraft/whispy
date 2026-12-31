# `utils.conversations.v3.created`

<small>`utils/conversations/v3/created.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/conversations/v3/created.py)</small>

Conversation-created delivery for v3-derived rows.

Source recordings suppress the legacy finalizer/close fanout, so a derived conversation owes it
exactly once, when it first becomes a visible completed conversation with notes. The obligation is a
durable row marker armed by the notes settle (or a hidden-to-visible flip); this module drains it
through the existing `trigger_external_integrations`, with a stable idempotency key so a replay after
a lost acknowledgement deduplicates at the receiver, as the legacy durable finalizer does.

**`RETRY`** = `timedelta(minutes=5)`


## Functions

### `idempotency_key(cid)`

### `async deliver(uid)`

Deliver every owed conversation-created fanout for one owner; returns the count delivered.
