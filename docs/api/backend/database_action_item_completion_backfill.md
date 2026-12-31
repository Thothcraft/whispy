# `database.action_item_completion_backfill`

<small>`database/action_item_completion_backfill.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/action_item_completion_backfill.py)</small>

Bounded, resumable normalization of missing/null task completion fields.

No serving read writes data. The operator runs one explicit user's page at a
time. Snapshot preconditions preserve concurrent edits. The existing cheap
aggregation probe remains authoritative, so a late legacy restore cannot make
an old migration marker suppress tasks. No permanent marker is trusted.

## Functions

### `backfill_completion_page(uid: str, *, apply: bool = False, cursor: str | None = None, limit: int = 400, firestore_client: Any = None) -> dict`
