# `database.cells.feed`

<small>`database/cells/feed.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/cells/feed.py)</small>

Current-state device feed; sequence allocation lives only in store.py.

**`DEVICE_STALE_S`** = `90 * 24 * 3600.0`

**`FEED_RETENTION_S`** = `30 * 24 * 3600.0`

**`PULL_LIMIT_MAX`** = `500`


## class `ResyncRequired(CellWriteError)`

The client needs a fresh snapshot (mapped to HTTP 425 by the future router).

### `__init__(self, space_id: str, floor: int, epoch: int)`

## class `CursorAhead(CellWriteError)`

The cursor exceeds committed history; the future HTTP layer requests resync.

### `__init__(self, space_id: str, head: int, epoch: int)`

## class `ChangeEntry`

Decorators: `dataclass(frozen=True)`

- **`seq`** = `int`
- **`entity`** = `str`
- **`entity_id`** = `str`
- **`op`** = `str`
- **`rev`** = `int`
- **`actor_uid`** = `str`
- **`client_mutation_id`** = `str | None`
- **`ts`** = `float`

## class `PullPage`

Decorators: `dataclass`

- **`entries`** = `list[ChangeEntry]`
- **`rows`** = `dict[tuple[str, str], dict[str, Any] | None]`
- **`next_cursor`** = `int`
- **`head`** = `int`
- **`epoch`** = `int`

## class `SnapshotPage`

Decorators: `dataclass`

- **`rows`** = `list[dict[str, Any]]`
- **`entries`** = `list[ChangeEntry]`
- **`next_page_token`** = `str | None`
- **`head`** = `int`
- **`epoch`** = `int`

## class `Feed`

- **`pool`** = `Pool`

### `floor(self, space_id: str, *, now: float) -> int`

### `pull(self, space_id: str, *, cursor: int, limit: int = 200, now: float) -> PullPage`

Read a consistent committed page. A racing purge may yield a stale page;
the next request observes its fence. Head and entries share a snapshot so
advancing past a feed=false tail can never skip a concurrent feed write.

### `snapshot(self, space_id: str, *, after: tuple[str, str] | None = None, limit: int = 200, since: int = 0, now: float) -> SnapshotPage`

Read keyset pages of current state (not historical documents).

Clients retain page 1's head as the post-snapshot cursor, never the last
page's head, and restart if epoch changes between pages. Commit-ordered
sequences ensure every change through page 1's head is reflected in
later pages; a subsequent pull catches changes to earlier pages.
A purge racing a page may yield a stale page; the next hits the fence.
Rows and latest deletion entries share one address-keyed page budget.
Recreated rows suppress older tombstones. Deletes are retained by
compaction, so snapshot?since alone can reconcile deleted local rows.

### `set_cursor(self, space_id: str, device_id: str, *, last_seq: int, now: float) -> None`

### `compact(self, space_id: str, *, now: float) -> int`

## Functions

### `read_enrolled_head(conn: Any, space_id: str) -> tuple[int, int]`

## Internal functions

### `_floor(conn: Any, space_id: str, now: float) -> tuple[int, int, int]`
