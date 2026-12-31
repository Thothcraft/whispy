# `database.jobstore.connection`

<small>`database/jobstore/connection.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/jobstore/connection.py)</small>

Minimal bounded connection pool for the job store.

Cloud Run instances cap the pool at 4 (plan A risk 3: connection storms). psycopg 3 is imported
lazily so importing this package never requires the driver in processes that do not select
Postgres. IAM / Cloud SQL connector auth (A2, staging) plugs in through ``connect=``; the default
dials a DSN directly.

**`MAX_POOL_SIZE`** = `4`


## class `Pool`

### `__init__(self, dsn: str, *, size: int = MAX_POOL_SIZE, connect: Callable[[], Any] | None = None)`

### `connection(self, timeout: float = 30.0, *, existing_only: bool = False) -> Iterator[Any]`

`@contextmanager`

### `close(self) -> None`

## Functions

### `sql() -> Any`

Return psycopg's SQL composition helpers without making the driver a package import requirement.

### `configure(conn: Any) -> Any`

Per-connection setup: restore Firestore-native values (datetime, bytes) when reading jsonb.

### `dial(dsn: str) -> Any`

### `iam_connector(host: str, database: str, user: str, *, port: int = 5432) -> Callable[[], Any]`

Connect to Cloud SQL over its private IP with IAM database auth, no connector library.

The password is a short-lived OAuth token with the ``sqlservice.login`` scope, minted per connection
from application default credentials (the service account running the job); TLS is required.
``user`` is the IAM database user, e.g. ``staging-runtime@based-hardware-dev.iam`` (the service
account email without ``.gserviceaccount.com``).

## Internal functions

### `_psycopg()`
