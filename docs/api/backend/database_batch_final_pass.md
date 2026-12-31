# `database.batch_final_pass`

<small>`database/batch_final_pass.py` · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/backend/database/batch_final_pass.py)</small>

Read-only, privacy-fenced references for enrichment's batch final pass.

## class `ReferenceUnavailable(ValueError)`

A valid owner reference whose lifecycle prevents this pass.

### `__init__(self, outcome, reason = None)`

## Functions

### `load_reference(store, uid, unit, conversation_id, *, read_budget = None)`
