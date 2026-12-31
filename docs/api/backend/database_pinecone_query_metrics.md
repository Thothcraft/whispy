# `database.pinecone_query_metrics`

<small>`database/pinecone_query_metrics.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/pinecone_query_metrics.py)</small>

Best-effort, process-local Pinecone query accounting with closed label sets.

Kept independent of utils.metrics so the provider boundary does not import the
application metrics graph. All application exporters use the default registry.

**`FAMILIES`** = `frozenset({'ns1', 'ns2', 'ns3', 'ns4', 'ns_x', 'ns_tchunks', 'workstream-association-v1'})`

**`CALLERS`** = `frozenset({'query_vectors', 'query_vectors_by_metadata', 'query_workstream_association_candidates', 'find_similar_memori`

**`QUERIES`** = `Counter('omi_pinecone_queries_total', 'Pinecone provider query attempts by shared namespace family, routed mode and boun`

**`READ_UNITS`** = `Counter('omi_pinecone_read_units_total', 'Pinecone read units reported on successful query responses', ['family', 'route`

**`MISSING_USAGE`** = `Counter('omi_pinecone_query_missing_usage_total', 'Successful Pinecone queries without read-unit usage; no units are inf`

**`METERING_ERRORS`** = `Counter('omi_pinecone_query_metering_errors_total', 'Swallowed Pinecone query metering errors')`


## Functions

### `record_metering_error() -> None`

### `record_query(family: str, routed_namespace: str, caller: str, response: Any, *, succeeded: bool) -> None`

No network, logs, retries or owner labels; never affect provider outcomes.

## Internal functions

### `_field(value: Any, name: str) -> Any`
