# `database.sync_pipeline_indexes`

<small>`database/sync_pipeline_indexes.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/sync_pipeline_indexes.py)</small>

Sync dispatch and dormant batch queue index ownership.

The legacy sequencer requirements are preserved exactly; batch requirements
are stage-isolated. Exported through firestore_index_registry only.

**`_BATCH_PIPELINE_INDEXES`** = `tuple((FirestoreIndexRequirement(f'{namespace}_{name}', f'{namespace}_jobs', 'COLLECTION', fields + (_asc('__name__'),))`

**`_BATCH_PROJECTION_INDEXES`** = `tuple((FirestoreIndexRequirement(f'{namespace}_projection', f'{namespace}_results', 'COLLECTION', (_asc('projection_stat`

**`_BATCH_PROJECTION_FINISH_INDEXES`** = `tuple((FirestoreIndexRequirement(f'{namespace}_projection_finish', f'{namespace}_results', 'COLLECTION', (_asc('projecti`

**`_BATCH_CONTROL_INDEXES`** = `tuple((FirestoreIndexRequirement(f'{namespace}_control_{priority}_{pool}', f'{namespace}_control', 'COLLECTION', (_asc(f`

**`SYNC_PIPELINE_INDEX_REQUIREMENTS`** = `(FirestoreIndexRequirement('sync_backfill_pending_uid_sort', 'sync_backfill_pending', 'COLLECTION', (_asc('uid'), _asc('`


## Internal functions

### `_asc(field_path: str) -> FirestoreIndexField`
