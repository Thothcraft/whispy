# `database.batch_pipeline_indexes`

<small>`database/batch_pipeline_indexes.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_indexes.py)</small>

Dedicated batch scheduler indexes, including admissible capacity counts.

**`BATCH_PIPELINE_INDEX_REQUIREMENTS`** = `(*(FirestoreIndexRequirement(f'{stage}_batch_projection_outbox_due', f'batch_pipeline_{stage}_results', 'COLLECTION', tu`


## Internal functions

### `_asc(field)`

### `_desc(field)`
