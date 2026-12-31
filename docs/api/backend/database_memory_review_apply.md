# `database.memory_review_apply`

<small>`database/memory_review_apply.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/memory_review_apply.py)</small>

Canonical commit bridge for fenced reversible Review memory lifecycle edits.

Review owns the raw snapshot comparisons and journal in the same transaction;
this module reuses canonical commit, source/account gates and projection intents.

## Functions

### `commit_review_memory_items(transaction, db_client, uid, operation_id, items, *, source_generation, stamp = False, new_evidence = None)`

Canonical commit/outboxes for a fenced reversible Review lifecycle edit.

All item/source comparisons and the encrypted Review journal are owned by
the caller in this same transaction. Never rewrites legacy projections.
