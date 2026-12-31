# `database.jobstore.copy_connections`

<small>`database/jobstore/copy_connections.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/jobstore/copy_connections.py)</small>

Process-owned connections for the optional jobstore copy and its erasure.

Namespaces and cold purge calls share two normal connections and one connection
reserved for erasure. These are local ceilings, not a fleet admission policy.
Pools are lazy and live for the process lifetime; a target change requires a
process restart so it cannot manufacture another connection allowance.

## class `CopyPools`

Decorators: `dataclass(frozen=True)`

- **`target`** = `tuple[str, str, str]`
- **`normal`** = `connection.Pool`
- **`erasure`** = `connection.Pool`

## Functions

### `copy_pools(host: str, database: str, user: str) -> CopyPools`

Return one lazy pair for the fixed process target; never dial here.
