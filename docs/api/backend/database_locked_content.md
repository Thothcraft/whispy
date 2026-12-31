# `database.locked_content`

<small>`database/locked_content.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/locked_content.py)</small>

Shared bounded mechanics for upgrade/reset access restoration.

## Functions

### `unlock_query_rows(database: Any, query: Any, update: dict[str, Any], *, limit: int | None = None, on_commit: Callable[[], None] | None = None) -> int`

### `has_recoverable_locked_content(uid: str) -> bool`

True when any paid-lock row still needs the upgrade unlock.

One keys-only document per collection, stopping at the first hit. Callers
use this to skip an unbounded rewrite when nothing is locked.
