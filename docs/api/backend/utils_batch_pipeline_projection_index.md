# `utils.batch_pipeline.projection_index`

<small>`utils/batch_pipeline/projection_index.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/projection_index.py)</small>

Search and people-stats convergence owed by owner-chain assignments.

The step is fail-open and converges to durable state, so it need not run inside
the ordered chain. Walks record each committed canonical and its donor lineage;
one flush converges each touched conversation once, so a heavy owner pays the
lineage deletes (which retry any earlier failed delete) once per flush, not once
per row. Pending
work is in memory only: a lost flush degrades search freshness exactly like a
Typesense outage does today.

## class `ProjectionIndex`

### `__init__(self, clock = time.monotonic)`

### `owed(self) -> bool`

`@property`

### `has_owed(self, owner_id: str) -> bool`

### `defer(self, uid: str, conversation_id: str, donors: list[str]) -> None`

### `flush(self, owner_id: str | None = None) -> int`

Converge owed owners; an owner id scopes recovery wakes.

Returns owners flushed. One flusher runs at a time.

A single flusher keeps an older read of a conversation from landing after
a newer one. A deferral that arrives while another flush finishes is
picked up by the next drain step or serving tick.
