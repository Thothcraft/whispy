# `database.batch_pipeline_transaction_attempt`

<small>`database/batch_pipeline_transaction_attempt.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_transaction_attempt.py)</small>

Batch transaction attempt hooks; pace before BeginTransaction, including retries.

The SDK calls _begin for each inner retry; the store's outer retry also creates
a fresh transaction here. Never wait for a permit while a transaction is open.

**`_DIRECT_READ_KINDS`** = `{'first_pending': 'jobs_query', 'pending_page': 'jobs_query', 'first_ready_pending': 'jobs_query', 'fresh_first_pending'`


## Functions

### `note_direct_reads(view: Any) -> None`

Record read kinds on this attempt's view; leave class methods untouched.

### `prepare_transaction(client, before_attempt = None, **options)`
