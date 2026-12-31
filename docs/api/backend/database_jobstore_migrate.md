# `database.jobstore.migrate`

<small>`database/jobstore/migrate.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/jobstore/migrate.py)</small>

Versioned, expand-only SQL migrations for the job store.

Files are ``migrations/NNNN_name.sql`` applied in order, each in one transaction, serialized across
processes by a session advisory lock. ``schema_migrations`` records each file's checksum: editing an
applied migration is refused, never silently re-run. A migration may not contract the schema
(DROP / RENAME / ALTER ... TYPE / SET NOT NULL) unless the file carries the explicit
``-- contract: <reason>`` marker; contract steps ship one train after the expand (plan A risk 4).

**`MIGRATIONS_DIR`** = `Path(__file__).parent / 'migrations'`

**`_NAME`** = `re.compile('^(\\d{4})_([a-z0-9_]+)\\.sql$')`

**`_CONTRACTING`** = `re.compile('\\b(DROP\\s+(TABLE|COLUMN|INDEX|SCHEMA|CONSTRAINT)|RENAME\\s+(TO|COLUMN)|ALTER\\s+COLUMN\\s+\\w+\\s+(TYPE|SE`

**`_LOCK_ID`** = `1869441651`


## class `MigrationError(RuntimeError)`

## class `Migration`

Decorators: `dataclass(frozen=True)`

- **`version`** = `int`
- **`name`** = `str`
- **`sql`** = `str`

### `checksum(self) -> str`

`@property`

## Functions

### `load(directory: Path = MIGRATIONS_DIR) -> list[Migration]`

### `migrate(conn: Any, directory: Path = MIGRATIONS_DIR) -> list[int]`

Apply pending migrations; return the versions applied by this call.

### `current_version(conn: Any) -> int`

## Internal functions

### `_strip_comments(sql: str) -> str`
