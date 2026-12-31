# `database.sync_live_overlap`

<small>`database/sync_live_overlap.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/sync_live_overlap.py)</small>

Bounded metadata discovery for the sync/live assignment transaction.

## Functions

### `find_sync_live_overlap_candidates(user_ref, incoming: dict, *, diagnostics: dict | None = None) -> tuple[str, ...]`

Bounded metadata discovery using the existing temporal lookup index.

No plaintext is read here. The assignment transaction rechecks the full row.
Discovery failure restores normal visible sync intake immediately; it never
creates a hidden row or waits for another upload to publish captured speech.
