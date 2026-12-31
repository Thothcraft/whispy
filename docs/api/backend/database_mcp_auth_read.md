# `database.mcp_auth_read`

<small>`database/mcp_auth_read.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/mcp_auth_read.py)</small>

Bounded Firestore reads for the MCP request-gating authentication path.

Bearer-token lookups gate every MCP request and run synchronously on a shared
thread pool, so they must fail fast rather than wait out a Firestore outage: the
client's default retry deadline for a document read is 300 seconds, and an MCP
client that keeps retrying (connectors do) would pin one pool worker per
in-flight request for five minutes each until the pool is exhausted and every
other Firestore caller in the process stalls behind it.

A few seconds is far beyond a healthy auth read (tens of milliseconds) and far
below that failure mode. Exhausting the bounded retry raises a
``google.api_core`` error, which the MCP router turns into a 503 with
``Retry-After`` — a retryable "come back shortly", never a 401 that would make a
connector discard a perfectly good token over a transient backend problem.

**`MCP_AUTH_DB_TIMEOUT_SECONDS`** = `float(os.getenv('MCP_AUTH_DB_TIMEOUT_SECONDS', '5'))`


## Functions

### `mcp_auth_db_retry() -> Any`

Return the bounded retry policy, built once on first use.

Built lazily rather than at import time: ``google.api_core.retry`` drags in
``google.auth`` and its credential machinery, and this module sits on the
import path of every MCP router. Keeping production imports cheap is the
Tier-1 rule in ``docs/test_isolation.md``.

### `mcp_auth_read(reference: Any) -> Any`

Read a document on the auth path with the bounded deadline.

### `mcp_auth_stream(query: Any) -> Any`

Stream a query on the auth path with the bounded deadline.
