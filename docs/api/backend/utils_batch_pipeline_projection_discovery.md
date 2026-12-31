# `utils.batch_pipeline.projection_discovery`

<small>`utils/batch_pipeline/projection_discovery.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/utils/batch_pipeline/projection_discovery.py)</small>

Independent bounded discovery cursors for assignment and durable follow-ups.

**`MAIN_PASS_SECONDS`** = `1800.0`

**`RECENT_OFFERED_PRUNE`** = `4096`

**`MAIN_RESTART_HEAD_SHARE`** = `0.125`


## class `ProjectionDiscovery`

### `__init__(self, store, *, states: tuple[str, ...] | None = None, recent: bool = False, on_page = None, outbox_coverage = None)`

### `next(self, limit: int = 100, due_before: float | None = None, *, exclude_async: bool = False, followup_due_before: float | None = None) -> list[str]`

### `observe(self, rows: list[str], scope: dict) -> None`

### `read_page(self, **scope)`

### `recent_page(self, limit: int, scope: dict) -> tuple[list[str], int]`

Rows from the newest commits this process has not offered yet, and rows read.

Each tick reads up to half a page, oldest first, from a random point in the last
`projection_recent_discovery_seconds`. There is no cursor: replicas land on
different points and a restarted process behaves like any other. A row is offered
here once per process run: its entry outlives its time in the window. The memory
is per process, so a restart can offer a row once more. A failed query costs only
this half page.
