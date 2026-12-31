# `database.lifecycle_metrics_indexes`

<small>`database/lifecycle_metrics_indexes.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/lifecycle_metrics_indexes.py)</small>

Pure index declarations for lifecycle alarm samplers and minimal CI.

**`INDEX_REQUIREMENTS`** = `(_index('enrichment_summary_repair_stock', 'sync_reprocess_outbox', 'summary_repair', 'due_at'), _index('enrichment_acti`


## Internal functions

### `_index(name, collection, *fields)`
