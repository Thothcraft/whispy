# `database.pinecone_provider_errors`

<small>`database/pinecone_provider_errors.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/pinecone_provider_errors.py)</small>

Only explicit provider namespace absence is a successful delete no-op.

**`BARRIER_ID`** = `'__omi_partition_freshness_v1'`


## Functions

### `barrier_record(dimension: int) -> dict`

An internal namespace watermark, excluded by every owner UID filter.

### `is_missing_namespace(error: Exception) -> bool`
