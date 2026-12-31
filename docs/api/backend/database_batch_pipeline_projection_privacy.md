# `database.batch_pipeline_projection_privacy`

<small>`database/batch_pipeline_projection_privacy.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_pipeline_projection_privacy.py)</small>

Ordering-only privacy holds; no conversation, ledger, usage or audio writes.

**`HOLD_REASONS`** = `frozenset({BatchPrivacyReason.ACCOUNT_DELETED, BatchPrivacyReason.ACCOUNT_MISSING, BatchPrivacyReason.DATA_PROTECTION_CH`


## Functions

### `checkpoint(entry)`

### `hold(store, segment_id, binding, now, reason, *, policy)`

### `resume(store, segment_id, binding, now, *, policy)`

An explicit replay restores progress only after all ordinary fences pass.

### `completed_checkpoint_fields(entry, *, quarantined = False)`

## Internal functions

### `_hold_receipt(receipt)`
