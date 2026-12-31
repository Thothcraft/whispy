# `database.jobstore.reconcile`

<small>`database/jobstore/reconcile.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/jobstore/reconcile.py)</small>

Bounded operator census/backfill and retirement of non-authoritative copies.

Each call visits one key-ordered page, never a whole-table key set. Run both
sources repeatedly: primary pages fill unchanged historical documents; copy
pages retire vanished/excluded documents, including copies that missed their
last TTL-stamping refresh. Expiry and lease clocks NEVER authorize deletion:
only a fresh primary absence or the shared cohort projection does. A present
legal hold therefore remains exactly as the authoritative primary represents it.

Cursors are sensitive operator state: URL-safe base64 JSON is opaque, NOT
encrypted. Persist privately; never include a cursor in public reports/logs.
Exceptions return no new checkpoint. Apply pages commit atomically and can be
retried idempotently from the previous cursor. An end-of-pass observation is
not a snapshot/coverage guarantee while writers are active; schedule rotations.

**`_TYPED`** = `frozenset({'jobs', 'results', 'control'})`

**`_MAX_CURSOR_BYTES`** = `16384`

**`_MAX_ROWS`** = `1000`


## class `PageCounts`

Decorators: `dataclass`

- **`scanned`** = `int`
- **`selected`** = `int`
- **`excluded`** = `int`
- **`unknown_owner`** = `int`
- **`stale`** = `int`
- **`deleted`** = `int`
- **`matched`** = `int`
- **`copied`** = `int`
- **`primary_reads`** = `int`
- **`statements`** = `int`

## class `PageResult`

Decorators: `dataclass`

- **`counts`** = `PageCounts`
- **`end_of_pass`** = `bool`
- **`cursor`** = `str | None`

### `public_report(self) -> dict`

Counts/progress only, deliberately excluding the sensitive cursor.

## class `_Budget` *(internal)*

### `__init__(self, seconds: float, primary_reads: int, statements: int, counts: PageCounts)`

### `remaining(self) -> float`

### `read(self, count: int) -> float`

### `statement(self, count: int = 1) -> None`

## class `_BoundedConnection` *(internal)*

All called store SQL shares one absolute deadline and statement counter.

### `__init__(self, conn: Any, budget: _Budget)`

### `execute(self, query, params = None)`

## Functions

### `decode_cursor(cursor: object, namespace: str, source: str, table: str) -> str | None`

### `process_page(dual: DualStore, *, source: str, table: str, cursor: str | None = None, max_rows: int = 100, max_primary_reads: int = 200, max_statements: int = 2000, budget_s: float = 10.0, apply: bool = False) -> PageResult`

Reconcile one bounded page; failures raise without publishing a cursor.

``source='primary'`` fills historical copies; ``source='copy'`` performs
the rotating copy census, including vanished primaries and cohort shrink.
Primary reads include discovery documents AND fresh exact-key rereads.
Statements include timeout settings and reserved BEGIN/COMMIT controls.
The caller must prewarm the target pool using its separately bounded
connection setup; a page never starts credential refresh/cold connection IO.

## Internal functions

### `_encode_cursor(namespace: str, source: str, table: str, key: str) -> str`

### `_primary_keys(primary: Any, table: str, after: str | None, limit: int, budget: _Budget) -> list[str]`

### `_copy_keys(conn: Any, namespace: str, table: str, after: str | None, limit: int) -> list[str]`

### `_current(primary: Any, keys: list[tuple[str, str]], budget: _Budget) -> dict`
