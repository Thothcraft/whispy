# `database.batch_pipeline_coalescing_completion`

<small>`database/batch_pipeline_coalescing_completion.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_coalescing_completion.py)</small>

Original receipt completion in the merged projection's atomic transaction.

Membership is committed with unit admission, before a worker can complete.
Read every original before any write; projection's live privacy/binding guard
remains the authority for completion. No poll or surviving hold row is needed.

## Functions

### `manifest(group)`

### `prepare(client, namespace, transaction, binding, ledger)`

### `write(transaction, prepared, result, now)`

Write-only after all siblings, privacy fences and original rows were read.
