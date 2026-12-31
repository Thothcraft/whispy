# `database.jobstore.backfill`

<small>`database/jobstore/backfill.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/jobstore/backfill.py)</small>

A6 backfill, staging dry run: census the Firestore batch documents against their Postgres copies, then
(``apply``) copy every missing or differing one.

Firestore stays the primary and the only authority. Each copy goes through the A2 mirror's own path
(``DualStore.copy_current``): the key's Postgres advisory lock, then a fresh, lock-free ``get_all`` of the
primary's current state. A backfill page therefore never regresses a row that a live mirror updated after the
census read it, and a document deleted meanwhile is deleted from Postgres too. Rerunnable and idempotent.

Only the ten mirrored batch tables are read; customer documents (``conversations``, ``content``) never
are. The report holds counts only, never a key, id or value. Postgres-only rows are counted, not deleted.

**`PAGE_SIZE`** = `100`

**`COPY_BUDGET_S`** = `10.0`

**`_TYPED`** = `{'jobs', 'results', 'control'}`


## class `TableReport`

Decorators: `dataclass`

- **`firestore`** = `int`
- **`match`** = `int`
- **`mismatch`** = `int`
- **`missing`** = `int`
- **`uncomparable`** = `int`
- **`postgres_only`** = `int`
- **`copied`** = `int`
- **`copy_errors`** = `int`

## Functions

### `postgres_keys(conn: Any, namespace: str, table: str) -> set[str]`

### `backfill_table(dual: DualStore, client: Any, table: str, *, apply: bool, page_size: int = PAGE_SIZE) -> TableReport`

### `backfill(dual: DualStore, client: Any, tables: list[str], *, apply: bool, page_size: int = PAGE_SIZE) -> dict[str, dict]`

## Internal functions

### `_pages(client: Any, collection: str, page_size: int) -> Iterator[list[Any]]`

Firestore snapshots of ``collection`` in document-id order, one page at a time.
