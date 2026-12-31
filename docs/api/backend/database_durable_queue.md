# `database.durable_queue`

<small>`database/durable_queue.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/durable_queue.py)</small>

Firestore-touching durable-queue drain helpers and redrive.

Pure policy (outcomes, decide_attempt, drain_isolated, age helpers) lives in
``utils.durable_queue_policy`` so async callers can import it without the
async-blocker treating ``database.*`` as I/O. This module re-exports those
names for database-layer callers and owns the additive redrive patch.
Store-wide oldest-ready sampling lives in ``database.durable_queue_age``.

## Functions

### `redrive_patch(*, now: datetime) -> dict`

Additive fields to move a dead letter back to ready by identity.

``redriven_at`` is the age anchor for a later stale sweep. ``created_at`` stays
the original enqueue time, so a redrive of an old row is not immediately stale.
